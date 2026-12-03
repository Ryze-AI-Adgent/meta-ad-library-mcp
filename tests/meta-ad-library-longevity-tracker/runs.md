# Runs: meta-ad-library-longevity-tracker

### 2026-12-01, Codex, capture-sheet mode

- Ran version 1.1.0 from `SKILL.md` on the sample request and CSVs in this test folder. Recomputed the fixture results with `expected.py` and compared them with `expected.md`.
- Over 28 days, 9 IDs appeared, 18 were seen again and 2 dropped out of view. One was seen stopped. Of the 14 baseline families, 11 stayed active, 1 was seen stopped and 2 were missing. Six families were new to the capture, with five known launches and one unknown start.
- The [sample report](../../examples/real-run-longevity.md) uses only sample data. Its final link illustrates the next check.
- This run did not use a live connector, Claude runtime trigger tests or plugin evals.

### 2026-12-01, Claude Code, earlier capture-sheet run

The previous run log records a matching sample run by the skill author. The report in `examples/` now shows the Codex rerun above.
