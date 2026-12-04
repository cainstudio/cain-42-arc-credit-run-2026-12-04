# Frontier ARC-AGI-1 run — credit-blocked partial (2026-12-04)

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL**

**Status: `BLOCKED_CREDIT`. This is not an ARC-AGI benchmark score.**

## What was run

- Benchmark: ARC-AGI-1 public evaluation, **150 tasks** selected by `sha256(task_id)` ascending (declared subset).
- Model: **claude-sonnet-5-5** (frozen), $2/M input, $10/M output, cap **$3.00**.
- Prompt: train pairs + test input, return only the output grid as JSON.
- `temperature` omitted (deprecated by the model); `max_tokens` 2048.

## What happened

| Metric | Value |
|---|---:|
| Attempted | 150 |
| Answered before credit died | **68** |
| Blocked by credit | **82** |
| Parseable answers | **34** |
| Truncated at 2048 tokens | **26** |
| Correct (of parseable) | **0 / 34** |
| Spend | **$1.611858** |
| Cap | $3.00 |

The account returned `400 credit balance is too low` from task 69 onward. The harness originally retried 82 times because the credit check sat in the wrong exception branch; that is fixed (fail-fast now).

## What is valid and what is not

- **Valid:** 68 calls completed and their rows are recorded; 34 produced a parseable grid; **0/34 correct**. Wilson 95% upper bound on 0/34 is ≈10.2%.
- **Invalid as a benchmark:** 82 tasks never ran, and 34 answers were unparseable (mostly truncated). The 0/34 is biased toward tasks with small outputs and is **not** the model's ARC score.
- **Not claimed:** any ARC-AGI accuracy, any comparison to the 10/400 E280 object-centric result, any AGI/RSI capability.

## Defects found and fixed

1. **`temperature` is deprecated** for Sonnet 5.5 → 400 on every call until removed. Fixed by omitting it; recorded in `FREEZE.json`.
2. **`max_tokens` 2048 truncates large grids** → 26/68 answers unparseable. Default raised to **4096** for the next run; the prompt should request one grid per test pair.
3. **Credit errors were retried** (82 wasted attempts, $0) because the fail-fast check was only in the generic exception branch. Now `HTTPError` 400 `credit balance` stops immediately with `BLOCKED_CREDIT`.

## Reproduce / continue (funded key)

```bash
export ANTHROPIC_API_KEY=...
python3 freeze.py --model claude-sonnet-5-5 --input-price 2 --output-price 10 --cap <usd> --max-tokens 4096
python3 run.py --subset 150 --out run
python3 verify_offline.py --out run
```

Do not present a sub-400 run as the benchmark; use `SUBSET` or `PARTIAL_CAP`.

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL.**
