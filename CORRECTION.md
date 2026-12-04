# Correction — the run's 0 correct was a scoring bug

**The model did not score 0.**

| Quantity | Value |
|---|---:|
| Parseable answers | 34 |
| **Exact after independent re-score** | **29** |
| Parseable accuracy | **85.3%** |
| Lower bound over 150 attempted (all failures counted wrong) | **19.3%** |
| Lower bound over 68 answered | **42.6%** |

## The bug

`run.py` scored a task with:

```python
ok = len(pred) == len(t["test"]) and all(pred[i] == t["test"][i]["output"] ...)
```

`pred` is a **grid** (list of rows), while `t["test"]` is the list of test pairs (usually 1). So any grid with more than one row failed the length check and was recorded as wrong. All 34 parseable grids had more than one row, hence 0/34.

## Why it was caught

The near-miss analysis compared each prediction directly with `test[0]["output"]` and found 29 exact. That contradicted the run report, so the rows were re-scored independently with the dataset.

## What is now claimed

- **29/34 parseable = 85.3% exact** on the 34 answers that were parseable.
- **29/150 attempted = 19.3%** is a conservative lower bound; 82 tasks were credit-blocked and 26 answers were truncated, so the true full-set number is unmeasured.
- **No full ARC-AGI-1 benchmark score is claimed.**

The bug, the rows, and both numbers are preserved. The verifier now requires the buggy 0 in the raw field **and** the corrected 29 in the re-score.
