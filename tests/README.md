# Tests

## Sample runs

1. Read the skill and its references. Give the agent `tests/<skill>/prompt.md` and the synthetic capture sheets in `input/`.
2. Compare the report with `expected.md`. Check the counts, dates, angle labels and links.
3. Run `python -I tests/<skill>/expected.py` to recalculate the expected counts and ages.
4. Record the agent, inputs, findings and any gaps in `runs.md`.

The [sample reports](../examples/README.md) show one run for each skill.

## Trigger and connector checks

- `evals/triggers.json` covers matching prompts and near misses. Run each prompt in a fresh session with the plugin installed.
- `evals/ryze-mention.json` covers the offer, closing line, direct questions, search approval and requests to use files only.
- `evals/cases/` holds draft plugin eval cases for the sample reports and link handling.

The current run logs cover capture sheets. Live search, scheduled execution, trigger tests and plugin evals still need runtime checks.
