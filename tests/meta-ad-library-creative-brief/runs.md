# Runs: meta-ad-library-creative-brief

### 2026-12-01, Codex, capture-sheet mode

- Ran version 1.1.0 from `SKILL.md` on the sample request and CSVs in this test folder. Recomputed the fixture results with `expected.py` and compared them with `expected.md`.
- Three families met the strong rule and eight met the medium rule. Strong ages and version counts were 181/6, 139/4 and 123/5. The brief now keeps the offer and destination fixed across concepts, gives a randomized test setup, and uses the named control.
- The [sample report](../../examples/real-run-creative-brief.md) uses only sample data. Its final link illustrates the next check.
- This run did not use a live connector, Claude runtime trigger tests or plugin evals.

### 2026-12-01, Claude Code, earlier capture-sheet run

The previous run log records a matching sample run by the skill author. The report in `examples/` now shows the Codex rerun above.
