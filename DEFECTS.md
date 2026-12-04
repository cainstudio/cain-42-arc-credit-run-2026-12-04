# Harness defects found by the credit-blocked run

| # | Defect | Evidence | Fix |
|---|---|---|---|
| 1 | `temperature` deprecated for Sonnet 5.5 | 150 × HTTP 400 `invalid_request_error` | omit temperature; record `temperature_sent: false` |
| 2 | `max_tokens` 2048 truncates large grids | 26 / 68 answers hit the cap; 34 unparseable | default 4096; one call per test pair |
| 3 | credit errors retried | 82 attempts after balance exhausted | fail-fast on `HTTPError` 400 `credit balance` |

Each was found by a real call, not a review. The failures are preserved in `rows.jsonl`.
