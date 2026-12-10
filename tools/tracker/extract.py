import re, json
def select_list(sql, start_marker, end_marker):
    i=sql.index(start_marker)+len(start_marker); j=sql.index(end_marker, i)
    body=sql[i:j]
    # strip line comments
    body="\n".join(re.sub(r"\s--.*$","",l) if not l.strip().startswith("--") else "" for l in body.splitlines())
    items=[]; depth=0; cur=""; q=False
    for ch in body:
        if ch=="'" : q=not q
        if not q:
            if ch=="(": depth+=1
            elif ch==")": depth-=1
            elif ch=="," and depth==0: items.append(cur); cur=""; continue
        cur+=ch
    items.append(cur)
    out={}
    for it in items:
        it=it.strip()
        if not it: continue
        m=re.search(r"\s+AS\s+([A-Za-z_][A-Za-z0-9_]*)\s*$", it, re.S)
        if m: name=m.group(1); expr=it[:m.start()].strip()
        else: name=it.split(".")[-1].strip(); expr=it
        expr=re.sub(r"[ \t]+"," ",expr); expr=re.sub(r"\n\s*","\n",expr).strip()
        out[name]=expr
    return out
base_sql=open("/home/claude/repo/sql/01_auth0_events_view.sql").read()
base=select_list(base_sql, "WHERE detail_data_log_id IS NOT NULL\n)\nSELECT", "FROM ranked r")
gold_sql=open("/home/claude/repo/sql/30_auth0_soc_gold.sql").read()
gold=select_list(gold_sql, ")\nSELECT", "FROM logins l;")
logins_extra=select_list(gold_sql, "SELECT e.*,", "FROM cdl.auth0.auth0_events_v e")
print(len(base),"base;",len(gold),"gold;",list(logins_extra))
udf=re.search(r"RETURN (.*?);", base_sql, re.S).group(1)
# usage in DQ/TU
use={}
for f,pfx in [("10_data_quality_checks.sql","DQ"),("20_threat_use_cases.sql","TU")]:
    t=open("/home/claude/repo/sql/"+f).read()
    blocks=re.split(r"\n(?=-- (?:DQ|TU)-\d+)", t)
    for b in blocks:
        m=re.match(r"-- ((?:DQ|TU)-\d+) (.*)", b)
        if not m: continue
        use[m.group(1)]={"title":m.group(2).strip(),"text":b}
json.dump({"base":base,"gold":gold,"logins":logins_extra,"udf":udf,"use":{k:v["title"] for k,v in use.items()}},open("/home/claude/tracker/extracted.json","w"),indent=1)
# fields used per check
fields=set(base)|set(gold)
usage={k:sorted([f for f in fields if re.search(r"\b"+re.escape(f)+r"\b", v["text"])]) for k,v in use.items()}
json.dump(usage,open("/home/claude/tracker/usage.json","w"),indent=1)
for k in list(gold)[:6]: print(k,"=>",gold[k][:80].replace("\n"," "))
print([k for k in gold if k not in base and k not in logins_extra])
print(len(use),"checks")
