#!/usr/bin/env python3
import json, sys
from pathlib import Path
H=Path(__file__).resolve().parent
def main():
    f=[]; rows=[json.loads(l) for l in (H/"rows.jsonl").read_text().splitlines()]
    res=json.loads((H/"RESULT.json").read_text())
    answered=[r for r in rows if not r["error"]]; parsed=[r for r in answered if r["prediction"] is not None]
    if len(rows)!=150: f.append("attempted")
    if len(answered)!=68: f.append("answered")
    if len(parsed)!=34: f.append("parsed")
    if sum(r["correct"] for r in rows)!=0: f.append("run-recorded correct must be the buggy 0")
    import zipfile
    with zipfile.ZipFile('/root/cain-studio-platform/data/frontier_benchmarks/arc_agi_1_master.zip') as z:
        tasks={Path(n).stem:json.loads(z.read(n)) for n in z.namelist() if '/evaluation/' in n and n.endswith('.json')}
    exact=sum(1 for r in rows if r["prediction"] is not None and r["prediction"]==tasks[r["task_id"]]["test"][0]["output"])
    if exact!=29: f.append(f"rescored exact {exact}")
    if sum(1 for r in rows if r["error"] and "credit balance" in r["error"].lower())!=82: f.append("credit errors")
    if abs(sum(r["cost_usd"] for r in rows)-1.6119)>0.001: f.append("spend")
    if res["status"]!="BLOCKED_CREDIT_HARNESS_CORRECTED": f.append("status")
    if res.get("rescored_exact_parseable")!=29: f.append("rescored field")
    if res["benchmark_score"] is not None: f.append("must not claim benchmark score")
    print(json.dumps({"attempted":len(rows),"answered":len(answered),"parsed":len(parsed),"correct":res["correct"],
                      "credit_blocked":res["credit_blocked"],"spend":res["spend_usd"],"benchmark_score":res["benchmark_score"],"fails":f},indent=1))
    print("PASS" if not f else "FAIL"); return 0 if not f else 1
if __name__=="__main__": sys.exit(main())
