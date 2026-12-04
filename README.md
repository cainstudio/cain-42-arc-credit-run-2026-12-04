# CAIN-42 — Anthropic ARC-AGI run (credit-blocked, 2026-12-04)

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL**

**Status `BLOCKED_CREDIT`. Not a benchmark score. 0/34 parseable answers; 82 tasks never ran; $1.61 spent; key now exhausted.**

This repo preserves a real frontier-model attempt, its rows, its errors and the three harness defects it exposed. It exists so the failure is auditable, not hidden.

| Attempted | Answered | Credit-blocked | Parseable | Correct | Spend |
|---:|---:|---:|---:|---:|---:|
| 150 | 68 | 82 | 34 | 0 | $1.611858 |

- Model `claude-sonnet-5-5`, ARC-AGI-1 public evaluation, 150 hash-selected tasks.
- Cap $3.00; the account ran out at $1.61.
- `temperature` deprecated → removed; `max_tokens` 2048 truncated 26 answers → raised to 4096; credit errors retried 82 times → fail-fast fixed.

See `RUN_REPORT.md` for the full account. `verify_offline.py` checks the counts, the spend, the `BLOCKED_CREDIT` status, and that **no benchmark score is claimed**.

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL.**
