import json, re, sys
sys.path.insert(0,'/home/claude/tracker')
from meta import M, PLANNED, TOBUILD
from bronze_meta import B, NOT_CARRIED
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.utils import get_column_letter as L

X=json.load(open('extracted.json')); T=json.load(open('types.json')); U=json.load(open('usage.json'))
base,gold,logins,udf=X['base'],X['gold'],X['logins'],X['udf']
F="Arial"
HF=PatternFill("solid",fgColor="1F3864"); H=Font(name=F,bold=True,color="FFFFFF",size=10)
B_=Font(name=F,size=10); BB=Font(name=F,size=10,bold=True); IN=Font(name=F,size=10,color="0000FF")
YEL=PatternFill("solid",fgColor="FFF2CC"); SEC=PatternFill("solid",fgColor="D9E1F2")
thin=Side(style="thin",color="BFBFBF"); BD=Border(left=thin,right=thin,top=thin,bottom=thin)
WR=Alignment(wrap_text=True,vertical="top"); CT=Alignment(horizontal="center",vertical="top",wrap_text=True)
GREEN=PatternFill("solid",fgColor="C6EFCE"); AMB=PatternFill("solid",fgColor="FFEB9C"); RED=PatternFill("solid",fgColor="FFC7CE"); GREY=PatternFill("solid",fgColor="EDEDED")
wb=Workbook()
def title(ws,t,s):
    ws["A1"]=t; ws["A1"].font=Font(name=F,bold=True,size=14); ws["A2"]=s; ws["A2"].font=Font(name=F,italic=True,color="595959",size=10)
def hdr(ws,row,vals):
    for i,v in enumerate(vals,1):
        c=ws.cell(row,i,v); c.font=H; c.fill=HF; c.alignment=CT; c.border=BD
def put(ws,r,c,v,inp=False,center=False,bold=False):
    x=ws.cell(r,c,v); x.font=IN if inp else (BB if bold else B_); x.border=BD; x.alignment=CT if center else WR
    if inp: x.fill=YEL
    return x
def widths(ws,ws_w):
    for i,w in enumerate(ws_w,1): ws.column_dimensions[L(i)].width=w
def color(ws,rng):
    for t,f in [("Gap",RED),("Live",GREEN),("Pass",GREEN),("Yes",GREEN),("Planned",AMB),("To build",AMB),("Pending",AMB),("Fail",RED),("No",RED),("N/A",GREY)]:
        ws.conditional_formatting.add(rng,CellIsRule(operator="equal",formula=[f'"{t}"'],fill=f))

LISTS={"Status":["Live","Planned","To build"],"Validation":["Pending","Pass","Fail","N/A"],
       "Layer":["Gold → Splunk","CDL base only"],"Tier":["C1","C2","C3","C4"],
       "Kind":["Direct","Parsed","Lookup","Masked","Derived","Pipeline","Enrichment","Routing"]}

# ---------- field classification
def refs_bronze(expr):
    cols=sorted(set(re.findall(r"(?<![\w.])r\.(\w+)",expr)))
    paths=sorted(set(re.findall(r"'\$\.([^']+)'",expr)))
    s=", ".join(cols)
    if paths: s+=("; " if s else "")+"details: "+", ".join("$."+p for p in paths)
    return s
def kind_of(name, gexpr, bexpr):
    if name in PLANNED: return "Enrichment"
    if name in ("pii_leak","forward_to_splunk"): return "Routing"
    if name in logins or (gexpr and not re.fullmatch(r"l\.\w+",gexpr.strip())): return "Derived"
    b=bexpr or ""
    if re.search(r"sha2|redact_pii|regexp_replace\(r\.detail_data_user_name",b) or name in("user_masked",): return "Masked"
    if name in ("delivery_count","ingest_time","ingest_lag_sec","eb_id"): return "Pipeline"
    if re.search(r"\bc\.",b): return "Lookup"
    if "get_json_object" in b: return "Parsed"
    return "Direct"

EQUIV={
 "description":("reason","Splunk: use reason (redacted description or error message)"),
 "error_message":("reason","Splunk: use reason"),
 "detection_priority":("severity","Splunk: use severity (P1=high, P2=medium, P3=low)"),
 "user_hash":("user_key","Splunk: use user_key (same hash when username is present)"),
 "known_event_code":("","Databricks-only data quality flag; not needed in Splunk"),
 "admin_auth_strategy":("","GAP: TU-11 and TU-14 need it in Splunk. Add l.admin_auth_strategy to the gold SELECT (C1, safe to forward)"),
 "geo_lat":("","GAP for TU-06 in Splunk: build geo_coarse_latlon, or run iplocation on src_ip in SPL. Kept out of gold on purpose (precise location)"),
 "geo_lon":("","Same as geo_lat"),
 "geo_city":("","Kept in the CDL on purpose (precise location); Splunk has geo_country and geo_region"),
 "auth_amr_raw":("mfa_used","Splunk: use mfa_used"),
}
rows=[]
gold_names=list(gold)
for n in gold_names:
    g=gold[n].strip(); passthru=re.fullmatch(r"l\.(\w+)",g)
    src_name=passthru.group(1) if passthru else None
    if n in logins: bexpr=None; gsql=logins[n]
    else: gsql=g if not passthru else f"l.{src_name}  (pass-through from base)"
    bexpr=base.get(src_name) if passthru and src_name in base else None
    if not passthru and n not in logins:
        used=sorted(set(re.findall(r"\bl\.(\w+)",g))); bnote="Uses base fields: "+", ".join(used) if used else ""
    elif n in logins:
        used=sorted(set(re.findall(r"\be\.(\w+)",logins[n]))); bnote="Uses base fields: "+", ".join(used)
    else: bnote=bexpr or ""
    if n=="reason": bnote="Uses base fields: description, error_message (both redacted)"
    src=refs_bronze(bexpr) if bexpr else ""
    if not src and not passthru:
        src="; ".join(filter(None,[refs_bronze(base.get(u,"")) for u in re.findall(r"\b[le]\.(\w+)",gsql)]))
        src="; ".join(dict.fromkeys(src.split("; "))) if src else ""
    k=kind_of(n,g,bexpr)
    status="Planned" if n in PLANNED else "Live"
    grp,desc,tier,cim,handling=M[n]
    if n in PLANNED:
        src=PLANNED[n][0]; gsql=PLANNED[n][1]; bnote="Today: CAST(NULL) placeholder in 30_auth0_soc_gold.sql"
    if k=="Lookup" and not src: src="Event catalog (auth0_event_catalog.csv), joined on detail_data_type"
    rows.append(dict(field=n,bname=(src_name if passthru else n),layer="Gold → Splunk",group=grp,dtype=T['gold'].get(n,""),kind=k,status=status,src=src,desc=desc,tier=tier,
                     handling=handling,gsql=gsql,bsql=bnote,cim=cim))
# base-only
consumed={"strategy_type","description","error_message","user_hash","auth_amr_raw","detection_priority","known_event_code"}
for n in base:
    if n in gold or n=="strategy_type": continue
    grp,desc,tier,cim,handling=M[n]
    b=base[n]
    eq,gap=EQUIV.get(n,("",""))
    src_=refs_bronze(b) or ("Event catalog (auth0_event_catalog.csv), joined on detail_data_type" if "c." in b else "")
    rows.append(dict(field=n,bname=n,eq=eq,gap=gap,layer="CDL base only",group=grp,dtype=T['base'].get(n,""),kind=kind_of(n,None,b),status="Live",
                     src=src_,desc=desc,tier=tier,handling=handling,gsql="Not in gold",bsql=b,cim=""))
for n,grp,dt,desc,tier,cim,logic,src,why in TOBUILD:
    rows.append(dict(field=n,bname="",layer="Gold → Splunk",group=grp,dtype=dt,kind="Derived",status="To build",src=src,desc=desc,tier=tier,
                     handling="",gsql=logic,bsql="",cim=cim,why=why))
# usage
inv={}
for chk,flds in U.items():
    for f in flds: inv.setdefault(f,[]).append(chk)
def order(c): p,nm=c.split("-"); return (p,int(nm))
for r in rows: r["used"]=", ".join(sorted(inv.get(r["field"],[]),key=order)) or r.get("why","")

OV={
 "reason":dict(tier="C3",handling="redact_pii() in base table (best effort; see Masking Rules gaps)"),
 "api_path":dict(tier="C3",handling="redact_pii() in base table. GAP: URL-encoded emails (%40) not redacted",cim="object_path"),
 "description":dict(tier="C3"),"error_message":dict(tier="C3"),
 "api_method":dict(cim="command"),"target_user_id":dict(cim="object_id"),
 "actor_key":dict(cim="src_user (Change only)"),"user_key":dict(cim="user (Authentication); user for Change only if no actor"),
 "app_client_id":dict(cim="app_id (custom, not in CIM Authentication)"),"geo_country":dict(cim="src_country (custom)"),
 "user_domain":dict(kind="Derived",handling="Domain only; vanity/personal domains can identify a person"),
 "ip_prefix":dict(kind="Derived"),
 "severity":dict(src="Event catalog detection_priority (joined on detail_data_type)",gap="Uncatalogued codes (NULL priority) fall to 'low'. Watch DQ-05 or add known_event_code to gold"),
 "is_new_ip_for_user":dict(src="detail_data_date, detail_data_ip, detail_data_user_name / detail_data_user_id"),
 "is_new_country_for_user":dict(src="detail_data_date, detail_data_location_info_country_code, detail_data_user_name / detail_data_user_id"),
 "is_first_login_for_user":dict(src="detail_data_date, detail_data_user_name / detail_data_user_id"),
 "description":dict(tier="C3",gap="Splunk: use reason. Not identical: reason holds error_message when one exists, else description"),
}
for r in rows:
    for k,v in OV.get(r["field"],{}).items(): r[k]=v
    if r["status"]=="Planned":
        r["gap"]="Planned SQL: "+r["gsql"]; r["gsql"]="CAST(NULL AS "+(r["dtype"] or "STRING").upper()+")  -- placeholder until source is loaded"; r["bsql"]="n/a"
# TU-13: reason is an output alias, not an input
U["TU-13"]=[f for f in U["TU-13"] if f!="reason"]
inv={}
for chk,flds in U.items():
    for f in flds: inv.setdefault(f,[]).append(chk)
for r in rows: r["used"]=", ".join(sorted(inv.get(r["field"] if r["layer"]!="Gold → Splunk" else (r["bname"] or r["field"]),[]),key=order)) or r.get("why","")
# vendor_product constant
rows.insert(next(k for k,r in enumerate(rows) if r["layer"]=="CDL base only"),dict(field="vendor_product",bname="",layer="Gold → Splunk",group="Routing",dtype="string",kind="Derived",status="To build",src="constant",desc="Constant 'Auth0' for CIM. Can be set in Splunk props (EVAL) instead of SQL.",tier="C1",handling="",gsql="'Auth0' AS vendor_product",bsql="",cim="vendor_product",used="",gap="Add in SQL or as Splunk EVAL"))

# ---------- Read Me
rm=wb.active; rm.title="Read Me"
title(rm,"Auth0 SOC Schema: Field Mapping and Build Tracker","One schema, two consumers: SOC builds use cases in Splunk on the gold table; the CDL team monitors the same fields in Databricks.")
info=[("Purpose","Map every bronze column and every SOC field: what it means, where it comes from, how it is masked, the SQL that builds it, and which checks and use cases depend on it."),
("Flow","bronze_auth0 (raw, restricted)  →  auth0_events_v (base: dedupe, parse, mask)  →  auth0_soc_gold (SOC schema)  →  Splunk (rows with forward_to_splunk = true)"),
("Source of the SQL","The SQL in this workbook is extracted from the repo files 01_auth0_events_view.sql and 30_auth0_soc_gold.sql, not retyped. If the SQL changes, regenerate this tracker."),
("",""),
("Sheets",""),
("Summary","Counts by field kind, status and validation; use case readiness. All formulas."),
("Field Map","One row per field. Gold fields (what Splunk receives), base-only fields (CDL only) and fields still to build or enrich."),
("Bronze Inventory","All 60 bronze columns: meaning, sensitivity tier, and which base/gold fields they feed, or why they are not carried."),
("Masking Rules","Every sensitive data element: the rule, the exact SQL, where it is applied, the test and its result."),
("Use Case Coverage","Every data quality check (DQ) and threat use case (TU): the fields it uses and whether all of them reach Splunk."),
("",""),
("What Splunk never receives","Rows with event_code = resource_cleanup and rows with pii_leak = true (forward_to_splunk = false). These are visible only in Databricks."),
("Columns you fill in","Yellow cells with blue text: Owner, Target date, Real-data validation, Notes. Everything else is generated or calculated."),
("Field kind","Direct = copied from bronze · Parsed = pulled out of the details JSON · Lookup = from the event catalog · Masked = hashed or redacted · Derived = computed by rule · Pipeline = from ingestion metadata · Enrichment = from an external source (planned) · Routing = controls what goes to Splunk"),
("Status","Live = built and tested on synthetic data · Planned = column exists, enrichment source not connected yet (NULL) · To build = proposed new field, not in the SQL yet"),
("Tier","C1 internal · C2 confidential identifier (restricted Splunk index) · C3 pseudonymized personal data · C4 secret (never leaves bronze)"),
("Real-data validation","Pending until checked on real Auth0 data in Databricks. Synthetic tests do not replace this."),
("",""),
("Base view name","Use cases are written against the base view, so the Use Case Coverage sheet matches on this name. It differs from the gold name only for connection_type (base: strategy_type)."),
("Known gaps","1) TU-06 impossible travel needs latitude/longitude, kept in the CDL on purpose: build geo_coarse_latlon or use iplocation in SPL. 2) TU-11 and TU-14 need admin_auth_strategy, which is not in gold yet: add it (C1). 3) Six enrichment fields are NULL until their sources are loaded. 4) Masking gaps: URL-encoded emails (%40) in api_path, and phones without + / SSN not caught by pii_leak. See Masking Rules rows marked Gap."),
]
for i,(a,b) in enumerate(info,4):
    rm.cell(i,1,a).font=BB if a else B_; c=rm.cell(i,2,b); c.font=B_; c.alignment=Alignment(wrap_text=True,vertical="top")
_ri=4+[a for a,b in info].index("Columns you fill in"); rm.cell(_ri,1).fill=YEL; rm.cell(_ri,1).font=Font(name=F,size=10,bold=True,color="0000FF")
widths(rm,[24,120])

# ---------- Field Map
fm=wb.create_sheet("Field Map")
title(fm,"Field Map","Gold = what the SOC queries and Splunk receives. CDL base only = available in Databricks, not sent to Splunk.")
cols=["#","Field (gold = Splunk field name)","Databricks base view column","Layer","Group","Data type","Field kind","Status","Bronze source","Description","Tier","Masking / handling","Gold SQL logic (30_auth0_soc_gold.sql)","Base SQL logic (01_auth0_events_view.sql)","Splunk CIM field (FIELDALIAS/EVAL in props)","Used by (checks / use cases)","Splunk equivalent (base-only fields)","Gap / action","Owner","Target date","Real-data validation","Notes"]
hdr(fm,4,cols)
order_groups=["When","What happened","Who","From where","To what","How and risk","Admin changes","Correlation","Routing"]
lay_order={"Gold → Splunk":0,"CDL base only":1}
rows.sort(key=lambda r:(lay_order[r["layer"]], r["status"]=="To build", order_groups.index(r["group"])))
FR0=5
for i,r in enumerate(rows):
    rr=FR0+i
    vals=[i+1,r["field"],r["bname"],r["layer"],r["group"],r["dtype"],r["kind"],r["status"],r["src"],r["desc"],r["tier"],r["handling"],r["gsql"],r["bsql"],r["cim"],r["used"],r.get("eq",""),r.get("gap","")]
    for c,v in enumerate(vals,1): put(fm,rr,c,v,center=c in (1,6,7,8,11))
    fm.cell(rr,2).font=BB
    for c in (13,14): fm.cell(rr,c).font=Font(name="Consolas",size=9)
    for c in (19,20,21,22): put(fm,rr,c,"Pending" if c==21 else None,inp=True,center=(c==21))
    fm.cell(rr,20).number_format="yyyy-mm-dd"
FR1=FR0+len(rows)-1
for name,col in [("Status","H"),("Validation","U"),("Layer","D"),("Tier","K"),("Kind","G")]:
    idx=list(LISTS).index(name)+1; n=len(LISTS[name])
    d=DataValidation(type="list",formula1=f"=Lists!${L(idx)}$2:${L(idx)}${n+1}"); fm.add_data_validation(d); d.add(f"{col}{FR0}:{col}{FR1}")
d=DataValidation(type="date",operator="greaterThan",formula1="45000"); fm.add_data_validation(d); d.add(f"T{FR0}:T{FR1}")
color(fm,f"H{FR0}:H{FR1}"); color(fm,f"U{FR0}:U{FR1}")
fm.conditional_formatting.add(f"R{FR0}:R{FR1}",FormulaRule(formula=[f'LEFT(R{FR0},3)="GAP"'],fill=RED))
fm.conditional_formatting.add(f"D{FR0}:D{FR1}",CellIsRule(operator="equal",formula=['"CDL base only"'],fill=GREY))
widths(fm,[5,24,20,15,14,10,12,10,34,46,6,22,60,60,16,26,18,40,14,12,13,30])
fm.freeze_panes="C5"; fm.auto_filter.ref=f"A4:V{FR1}"

# ---------- Bronze Inventory
bi=wb.create_sheet("Bronze Inventory")
title(bi,"Bronze Inventory","All 60 columns of cdl.auth0.bronze_auth0 and where each one goes.")
hdr(bi,4,["#","Bronze column","Type","Description","Tier","Feeds base fields","Feeds gold fields","Disposition","Reason if not carried","Real-data validation","Notes"])
base_users={}
for n,e in base.items():
    for c in set(re.findall(r"(?<![\w.])r\.(\w+)",e)): base_users.setdefault(c,[]).append(n)
gold_users={}
for gname,gexpr in list(gold.items())+list(logins.items()):
    for bn in set(re.findall(r"\b[le]\.(\w+)",gexpr)):
        gold_users.setdefault(bn,set()).add(gname if gname not in logins or gname=="reason_src" else gname)
for i,(col,typ,desc,tier) in enumerate(B):
    rr=5+i
    bf=sorted(base_users.get(col,[]))
    if col=="detail_data_log_id": bf=sorted(set(bf+["log_id (dedupe key)"]))
    if col=="_z_ts_received": bf=sorted(set(bf+["ingest_time","ingest_lag_sec"]))
    gf=sorted(set(g for b_ in bf for g in gold_users.get(b_.split(" ")[0],[]) if g!="reason_src"))
    if any(x in ("description","error_message") for x in bf): gf=sorted(set(gf+["reason"]))
    if col.startswith("_z_") and col!="_z_ts_received": disp="Not carried"
    elif col in ("detail_data_client_id","detail_data_type"): disp="Carried"
    elif col in NOT_CARRIED and not bf: disp="Not carried"
    elif col=="detail_data_details": disp="Parsed (selected paths only)"
    elif any(k in ("user_key","user_masked","user_hash","user_id","admin_actor_id","actor_key","description","error_message","api_path") for k in bf): disp="Masked"
    elif col.startswith("detail_data_location_info_") and not gf: disp="CDL base only"
    else: disp="Carried"
    reason=("Pipeline metadata, bronze only" if col.startswith("_z_") and not NOT_CARRIED.get(col) else NOT_CARRIED.get(col,"")) if disp in ("Not carried","Parsed (selected paths only)") else ("Kept in the CDL; not sent to Splunk (PHI identifier)" if disp=="CDL base only" else "")
    vals=[i+1,col,typ,desc,tier,", ".join(bf),", ".join(gf),disp,reason]
    for c,v in enumerate(vals,1): put(bi,rr,c,v,center=c in (1,3,5,8))
    bi.cell(rr,2).font=BB
    put(bi,rr,10,"Pending",inp=True,center=True); put(bi,rr,11,None,inp=True)
BR1=5+len(B)-1
d=DataValidation(type="list",formula1="=Lists!$B$2:$B$5"); bi.add_data_validation(d); d.add(f"J5:J{BR1}")
color(bi,f"J5:J{BR1}")
for t,f in [("Not carried",GREY),("Masked",AMB),("Parsed (selected paths only)",AMB),("CDL base only",GREY),("Carried",GREEN)]:
    bi.conditional_formatting.add(f"H5:H{BR1}",CellIsRule(operator="equal",formula=[f'"{t}"'],fill=f))
bi.conditional_formatting.add(f"E5:E{BR1}",CellIsRule(operator="equal",formula=['"C4"'],fill=RED))
widths(bi,[5,40,11,52,6,30,34,16,44,13,28]); bi.freeze_panes="C5"; bi.auto_filter.ref=f"A4:K{BR1}"

# ---------- Masking Rules
mr=wb.create_sheet("Masking Rules")
title(mr,"Masking Rules","How each sensitive data element is handled before it can reach Splunk. SQL is extracted from the repo.")
hdr(mr,4,["#","Data element","Bronze column(s)","Tier","Rule","Applied in","Output field(s)","SQL logic","Test case","Synthetic test result","Real-data validation","Notes"])
MR=[
("Username (email, phone, username)","detail_data_user_name","C3","Salted SHA-256 of lower(trim(username)); falls back to masked user_id when username is empty, so one person can have two keys","Base table","user_key, user_hash",base["user_key"],"Same email in different case gives one user_key","Not tested in SQL (logic review)"),
("Username display","detail_data_user_name","C3","Keep first character and email domain; phones/usernames keep first character","Base table","user_masked, user_domain",base["user_masked"],"jane.doe@corp.com → j***@corp.com","Pass"),
("Email embedded in user ID","detail_data_user_id","C3","Keep connection prefix up to the last |, hash the rest","Base table","user_id",base["user_id"],"samlp|okta-conn|jane.doe@corp.com → samlp|okta-conn|<hash>","Pass"),
("Email embedded in admin ID","detail_data_details $.request.auth.user.user_id","C3","Same as user ID","Base table","admin_actor_id, actor_key",base["admin_actor_id"],"samlp|conn|admin@corp.com → samlp|conn|<hash>","Pass"),
("Free text: description","detail_data_description","C3","redact_pii(): JWT, bearer token, email, SSN, phone replaced with [REDACTED_*]","Base table","description → reason",base["description"],"Password changed for jane.doe@corp.com → ...[REDACTED_EMAIL]","Pass"),
("Free text: error message","detail_data_details $.error.message","C3","redact_pii()","Base table","error_message → reason",base["error_message"],"bad token eyJ... for t@x.com → [REDACTED_JWT] ... [REDACTED_EMAIL]","Pass"),
("API path","detail_data_details $.request.path","C3","redact_pii()","Base table","api_path",base["api_path"],"/api/v2/users-by-email?email=bob@corp.com → ...[REDACTED_EMAIL]","Gap"),
("URL-encoded PII in API path","detail_data_details $.request.path","C3","GAP: emails written as %40 (e.g. /api/v2/users/samlp|conn|jane%40corp.com) pass both redact_pii() and pii_leak","Base table (to add)","api_path","Proposed: cdl.auth0.redact_pii(url_decode(get_json_object(r.detail_data_details,'$.request.path'))), and add %40 to the pii_leak regex","jane%40corp.com in path → [REDACTED_EMAIL]","Gap"),
("Phones without + and SSN in pii_leak","description, error_message","C3","GAP: redact_pii() only catches phones with a leading +; pii_leak checks email, JWT, bearer only. 312-555-0101 in reason is forwarded","Base + Gold (to add)","reason","Proposed: extend phone regex to [0-9]{3}[-. ][0-9]{3}[-. ][0-9]{4} and add phone/SSN patterns to pii_leak","Call 312-555-0101 → [REDACTED_PHONE]","Gap"),
("redact_pii() function","n/a","n/a","Shared SQL function used by the three rules above","01_auth0_events_view.sql","n/a","CREATE OR REPLACE FUNCTION cdl.auth0.redact_pii(txt STRING) RETURNS STRING RETURN "+re.sub(r"\s+"," ",udf),"Phone +1 312 555 0101 and SSN 123-45-6789 in a description","Pass"),
("Request/response bodies, passwords, OTPs, secrets","detail_data_details (body, request.body, response.body, code, credentials)","C4","Never parsed into any column","Base table","none","Only listed JSON paths are extracted (see Field Map)","Secrets in sapi request/response body do not appear in any base or gold column","Pass"),
("Raw event copy","_z_raw","C4","Not selected by the base table","Bronze only","none","Column not referenced","n/a","By design"),
("Precise location","location_info city, latitude, longitude","C2","Kept in the CDL base table, not in gold/Splunk","Base table","geo_city, geo_lat, geo_lon","Not selected in 30_auth0_soc_gold.sql","n/a","By design"),
("IP, user agent, session and tracking IDs","detail_data_ip, client_ip, user_agent, tracking_id, details $.session_id","C2","Kept as-is for investigation; restrict the Splunk index to SOC/IR","Gold","src_ip, client_ip, user_agent, session_id, tracking_id","Pass-through","n/a","By design"),
("Anything the rules missed","11 gold columns: reason_src, user_id, admin_actor_id, actor_key, api_path, user_agent, app_name, connection, scope, session_id, tracking_id","C3","pii_leak re-scans those 11 columns for email, JWT, bearer token (not phone/SSN, not %40); row held back from Splunk","Gold table","pii_leak, forward_to_splunk",gold["pii_leak"],"Email planted in user_agent (no redaction rule) is flagged and held back","Pass"),
]
for i,r in enumerate(MR):
    rr=5+i
    vals=[i+1]+list(r)
    for c,v in enumerate(vals,1): put(mr,rr,c,v,center=c in (1,4,10))
    mr.cell(rr,2).font=BB; mr.cell(rr,8).font=Font(name="Consolas",size=9)
    put(mr,rr,11,"Pending",inp=True,center=True); put(mr,rr,12,None,inp=True)
MR1=5+len(MR)-1
d=DataValidation(type="list",formula1="=Lists!$B$2:$B$5"); mr.add_data_validation(d); d.add(f"K5:K{MR1}")
color(mr,f"J5:J{MR1}"); color(mr,f"K5:K{MR1}")
widths(mr,[5,28,32,6,40,18,24,70,40,14,13,28]); mr.freeze_panes="C5"

# ---------- Use Case Coverage
uc=wb.create_sheet("Use Case Coverage")
title(uc,"Use Case Coverage","Field names are as written in the SQL (base view names). Splunk-ready counts a field if it is in gold, or has a Splunk equivalent (e.g. description → reason). Columns E to I are formulas.")
hdr(uc,4,["ID","Type","Title","Fields used","# fields","# available in Splunk","# CDL only (gap)","Databricks ready?","Splunk ready?","SPL owner","Splunk status","Notes"])
checks=sorted(U.keys(),key=order)
titles=X["use"]
FMB=f"'Field Map'!$C${FR0}:$C${FR1}"; FMC=f"'Field Map'!$D${FR0}:$D${FR1}"; FMG=f"'Field Map'!$H${FR0}:$H${FR1}"; FMQ=f"'Field Map'!$Q${FR0}:$Q${FR1}"
for i,chk in enumerate(checks):
    rr=5+i; flds=",".join(U[chk])
    typ="Data quality" if chk.startswith("DQ") else "Threat use case"
    for c,v in enumerate([chk,typ,titles.get(chk,""),flds],1): put(uc,rr,c,v,center=c in (1,2))
    uc.cell(rr,1).font=BB
    D=f"D{rr}"
    put(uc,rr,5,f'=IF({D}="",0,LEN({D})-LEN(SUBSTITUTE({D},",",""))+1)',center=True)
    put(uc,rr,6,f'=SUMPRODUCT(ISNUMBER(SEARCH(","&{FMB}&",",","&{D}&","))*(({FMC}="Gold → Splunk")*({FMG}="Live")+({FMC}="CDL base only")*({FMQ}<>"")))',center=True)
    put(uc,rr,7,f'=SUMPRODUCT(ISNUMBER(SEARCH(","&{FMB}&",",","&{D}&","))*({FMC}="CDL base only")*({FMQ}=""))',center=True)
    put(uc,rr,8,f'=IF(SUMPRODUCT(ISNUMBER(SEARCH(","&{FMB}&",",","&{D}&","))*({FMG}="Live"))=E{rr},"Yes","No")',center=True)
    note=("Runs in Databricks only: reads bronze, the catalog, or rows Splunk never receives (pii_leak)" if chk in ("DQ-03","DQ-08","DQ-09","DQ-12","DQ-14") else "Data quality check: owned by CDL in Databricks; Splunk column is informational") if chk.startswith("DQ") else ""
    dbx_only=chk in ("DQ-03","DQ-08","DQ-09","DQ-12","DQ-14")
    if dbx_only: put(uc,rr,9,"N/A (Databricks only)",center=True)
    else: put(uc,rr,9,f'=IF(F{rr}=E{rr},"Yes",IF(G{rr}>0,"No: "&G{rr}&" field(s) CDL only","No: "&(E{rr}-F{rr})&" field(s) not live"))',center=True)
    put(uc,rr,10,None,inp=True); put(uc,rr,11,"Pending",inp=True,center=True); put(uc,rr,12,note or None,inp=True)
UC1=5+len(checks)-1
d=DataValidation(type="list",formula1="=Lists!$B$2:$B$5"); uc.add_data_validation(d); d.add(f"K5:K{UC1}")
color(uc,f"H5:H{UC1}"); color(uc,f"K5:K{UC1}")
uc.conditional_formatting.add(f"I5:I{UC1}",CellIsRule(operator="equal",formula=['"Yes"'],fill=GREEN))
uc.conditional_formatting.add(f"I5:I{UC1}",FormulaRule(formula=[f'LEFT(I5,2)="No"'],fill=AMB))
widths(uc,[8,15,48,52,9,11,10,12,22,14,12,34]); uc.freeze_panes="D5"

# ---------- Summary
sm=wb.create_sheet("Summary",1)
title(sm,"Summary","Calculated from the other sheets. No inputs here.")
hdr(sm,4,["Field kind","Live","Planned","To build","Total"])
for i,k in enumerate(LISTS["Kind"]):
    rr=5+i; put(sm,rr,1,k,bold=True)
    for j,s in enumerate(["Live","Planned","To build"]):
        put(sm,rr,2+j,f"=COUNTIFS('Field Map'!$G${FR0}:$G${FR1},$A{rr},'Field Map'!$H${FR0}:$H${FR1},\"{s}\")",center=True)
    put(sm,rr,5,f"=SUM(B{rr}:D{rr})",center=True)
tr=5+len(LISTS["Kind"])
put(sm,tr,1,"Total",bold=True)
for c in range(2,6): put(sm,tr,c,f"=SUM({L(c)}5:{L(c)}{tr-1})",center=True,bold=True)
r0=tr+2
hdr_row=r0; 
for i,v in enumerate(["Layer","Fields","Real-data validated (Pass)","Validation progress"],1):
    c=sm.cell(hdr_row,i,v); c.font=H; c.fill=HF; c.alignment=CT; c.border=BD
for i,lay in enumerate(LISTS["Layer"]):
    rr=hdr_row+1+i; put(sm,rr,1,lay,bold=True)
    put(sm,rr,2,f"=COUNTIF('Field Map'!$D${FR0}:$D${FR1},A{rr})",center=True)
    put(sm,rr,3,f"=COUNTIFS('Field Map'!$D${FR0}:$D${FR1},A{rr},'Field Map'!$U${FR0}:$U${FR1},\"Pass\")",center=True)
    x=put(sm,rr,4,f"=IF(B{rr}=0,0,C{rr}/B{rr})",center=True); x.number_format="0%"
r1=hdr_row+4
for i,v in enumerate(["Readiness","Count","Of","Share"],1):
    c=sm.cell(r1,i,v); c.font=H; c.fill=HF; c.alignment=CT; c.border=BD
items=[("Use cases (TU) ready in Splunk",f"=COUNTIFS('Use Case Coverage'!$B$5:$B${UC1},\"Threat use case\",'Use Case Coverage'!$I$5:$I${UC1},\"Yes\")",f"=COUNTIF('Use Case Coverage'!$B$5:$B${UC1},\"Threat use case\")"),
       ("Use cases (TU) ready in Databricks",f"=COUNTIFS('Use Case Coverage'!$B$5:$B${UC1},\"Threat use case\",'Use Case Coverage'!$H$5:$H${UC1},\"Yes\")",f"=COUNTIF('Use Case Coverage'!$B$5:$B${UC1},\"Threat use case\")"),
       ("Open field gaps (GAP rows + To build fields)",f"=COUNTIF('Field Map'!$R${FR0}:$R${FR1},\"GAP*\")+COUNTIF('Field Map'!$H${FR0}:$H${FR1},\"To build\")",f"=COUNTA('Field Map'!$B${FR0}:$B${FR1})"),
       ("Masking gaps open (Masking Rules, synthetic result = Gap)",f"=COUNTIF('Masking Rules'!$J$5:$J${MR1},\"Gap\")",f"=COUNTA('Masking Rules'!$B$5:$B${MR1})"),
       ("Masking rules validated on real data",f"=COUNTIF('Masking Rules'!$K$5:$K${MR1},\"Pass\")",f"=COUNTA('Masking Rules'!$B$5:$B${MR1})"),
       ("Bronze columns validated on real data",f"=COUNTIF('Bronze Inventory'!$J$5:$J${BR1},\"Pass\")",f"=COUNTA('Bronze Inventory'!$B$5:$B${BR1})"),
       ("Bronze columns carried (incl. masked/parsed)",f"=COUNTA('Bronze Inventory'!$B$5:$B${BR1})-COUNTIF('Bronze Inventory'!$H$5:$H${BR1},\"Not carried\")",f"=COUNTA('Bronze Inventory'!$B$5:$B${BR1})")]
for i,(a,b,c_) in enumerate(items):
    rr=r1+1+i; put(sm,rr,1,a,bold=True); put(sm,rr,2,b,center=True); put(sm,rr,3,c_,center=True)
    x=put(sm,rr,4,f"=IF(C{rr}=0,0,B{rr}/C{rr})",center=True); x.number_format="0%"
widths(sm,[42,12,22,18,10])

# ---------- Lists
ls=wb.create_sheet("Lists")
for j,(k,v) in enumerate(LISTS.items(),1):
    ls.cell(1,j,k).font=BB
    for i,x in enumerate(v,2): ls.cell(i,j,x).font=B_
for ws in wb.worksheets:
    ws.sheet_view.showGridLines = ws.title not in ("Read Me","Summary")
wb.save("/home/claude/tracker/Auth0_SOC_Field_Mapping_Tracker.xlsx")
print("rows",len(rows),"gold",sum(r['layer']=="Gold → Splunk" for r in rows),"bronze",len(B),"checks",len(checks),"FR1",FR1)
