# Databricks Delta Live Tables: Auth0 -> CDL (bronze/silver/gold/quarantine)
# Requires: auth0_normalize.py + event_map.json deployed as workspace files or a wheel.
import dlt, json
from pyspark.sql import functions as F, types as T
from auth0_normalize import normalize, validate_gold

RAW_PATH = spark.conf.get("auth0.raw_path")            # e.g. s3://cdl-landing/auth0/eventbridge/
HMAC_KEY = dbutils.secrets.get("cdl-auth0", "pii_hmac_key_k1").encode()


# ---------------- BRONZE: raw, immutable, RESTRICTED (C4). Short retention, tight ACLs.
@dlt.table(
    name="auth0_bronze",
    comment="Raw Auth0 EventBridge events. Contains C3/C4 data. Access: CDL platform + break-glass only.",
    table_properties={"quality": "bronze", "data_classification": "C4",
                      "delta.deletedFileRetentionDuration": "interval 7 days"},
    partition_cols=["event_date"],
)
@dlt.expect_or_drop("has_log_id", "log_id IS NOT NULL")
@dlt.expect("has_type", "event_code IS NOT NULL")
def auth0_bronze():
    # Firehose: enable 'new line delimiter' so each EventBridge event is one line
    return (spark.readStream.format("cloudFiles")
            .option("cloudFiles.format", "text")
            .load(RAW_PATH)
            .select(F.col("value").alias("raw"),
                    F.col("_metadata.file_path").alias("source_file"),
                    F.current_timestamp().alias("ingest_time"))
            .withColumn("log_id", F.coalesce(F.get_json_object("raw", "$.detail.log_id"),
                                             F.get_json_object("raw", "$.detail.data.log_id")))
            .withColumn("event_code", F.get_json_object("raw", "$.detail.data.type"))
            .withColumn("event_ts", F.to_timestamp(F.get_json_object("raw", "$.detail.data.date")))
            .withColumn("event_date", F.to_date("event_ts")))


# ---------------- SILVER: normalized + compliance-transformed, deduplicated
@F.udf(T.StringType())
def _norm(raw, ingest_time):
    rec = normalize(raw, HMAC_KEY, ingest_time=str(ingest_time))
    rec["violations"] = validate_gold(rec)
    return json.dumps(rec)

@dlt.table(name="auth0_silver", comment="Normalized Auth0 events, C3 tokenized, C4 dropped.",
           table_properties={"quality": "silver", "data_classification": "C3-tokenized"},
           partition_cols=["event_date"])
@dlt.expect("known_code", "event_code_known = true")
@dlt.expect("fresh_under_15m", "ingest_lag_sec < 900")
def auth0_silver():
    b = (dlt.read_stream("auth0_bronze")
         .withWatermark("event_ts", "2 hours")
         .dropDuplicatesWithinWatermark(["log_id"]))          # at-least-once delivery -> dedupe
    j = b.select("event_date", "event_ts", "ingest_time", _norm("raw", "ingest_time").alias("j"))
    return (j.withColumn("event_code_known", F.get_json_object("j", "$.known_event_code").cast("boolean"))
             .withColumn("violations", F.from_json(F.get_json_object("j", "$.violations"), "array<string>"))
             .withColumn("pii_leak", F.exists("violations", lambda v: v.startswith("pii_leak")))
             .withColumn("ingest_lag_sec", F.col("ingest_time").cast("long") - F.col("event_ts").cast("long"))
             .withColumnRenamed("j", "record_json"))


# ---------------- QUARANTINE: anything that failed the PII leak gate never reaches Splunk
@dlt.table(name="auth0_quarantine", table_properties={"data_classification": "C3"})
def auth0_quarantine():
    return dlt.read_stream("auth0_silver").where("pii_leak")


# ---------------- GOLD: Splunk export feed (clean only)
@dlt.table(name="auth0_gold_splunk", table_properties={"quality": "gold", "data_classification": "C2"})
@dlt.expect_or_fail("no_pii_in_gold", "pii_leak = false")
def auth0_gold_splunk():
    return dlt.read_stream("auth0_silver").where("NOT pii_leak").select("event_date", "event_ts", "record_json")


# ---------------- Splunk HEC forwarder (separate streaming job, not DLT)
# import requests
# def send_batch(df, batch_id):
#     hec = dbutils.secrets.get("cdl-auth0", "splunk_hec_token")
#     rows = [json.loads(r.record_json) for r in df.select("record_json").collect()]
#     payload = "\n".join(json.dumps({"time": r["_time"], "host": r["tenant_name"], "index": "auth0",
#                                     "sourcetype": "auth0:cdl", "source": "databricks:auth0_gold",
#                                     "event": r}) for r in rows)
#     resp = requests.post("https://hec.example:8088/services/collector/event",
#                          headers={"Authorization": f"Splunk {hec}",
#                                   "X-Splunk-Request-Channel": "<guid-for-indexer-ack>"},
#                          data=payload, timeout=30)
#     resp.raise_for_status()          # fail the micro-batch -> checkpoint not committed -> retried
# (spark.readStream.table("cdl.auth0.auth0_gold_splunk")
#       .writeStream.foreachBatch(send_batch)
#       .option("checkpointLocation", "s3://cdl-chk/auth0_hec/").trigger(processingTime="30 seconds").start())
