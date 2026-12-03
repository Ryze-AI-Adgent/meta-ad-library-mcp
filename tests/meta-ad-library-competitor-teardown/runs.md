# Runs: meta-ad-library-competitor-teardown

### 2026-12-01, Codex, capture-sheet mode

- Ran version 1.1.0 from `SKILL.md` on the sample request and CSVs in this test folder. Recomputed the fixture results with `expected.py` and compared them with `expected.md`.
- Brightleaf Home had 11 rows, 10 distinct IDs and 6 families (5 active, 1 inactive). The active ages were 139, 90, 41, 20 and 9 days. The inactive carousel ran for 105 days.
- The [sample report](../../examples/real-run-teardown.md) uses only sample data. Its final link illustrates the next check.
- This run did not use a live connector, Claude runtime trigger tests or plugin evals.

### 2026-12-01, Claude Code, earlier capture-sheet run

The previous run log records a matching sample run by the skill author. The report in `examples/` now shows the Codex rerun above.
