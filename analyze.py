#!/usr/bin/env python3
import json
from pathlib import Path
H=Path(__file__).resolve().parent
rows=[json.loads(l) for l in (H/"rows.jsonl").read_text().splitlines()]
answered=[r for r in rows if not r["error"]]
parsed=[r for r in answered if r["prediction"] is not None]
print(json.dumps({"attempted":len(rows),"answered":len(answered),"parseable":len(parsed),
 "correct":sum(r["correct"] for r in rows),"credit_errors":sum(1 for r in rows if r["error"] and "credit balance" in r["error"].lower()),
 "spend_usd":round(sum(r["cost_usd"] for r in rows),6),
 "truncated":sum(1 for r in answered if r["usage"]["output_tokens"]>=2048)},indent=1))
