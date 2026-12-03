# Examples

**Data:** [`data/ad-library-2026-11-30.csv`](data/ad-library-2026-11-30.csv) and [`data/ad-library-2026-11-02.csv`](data/ad-library-2026-11-02.csv) are two capture sheets of the Meta Ad Library, four weeks apart, for three made-up cleaning brands in Ireland: Brightleaf Home, PureNest and CleanCrate. Synthetic data, no real advertiser. The columns are the ones in each skill's `references/capture-guide.md`; use the file as a template for your own capture.

The examples deliberately include one ad captured twice, one active ad without a start date, an ad that turned inactive, long-running creatives copied into several crops, a new variant added to an old creative, and two ads that disappear between the captures.

**Recorded runs**, one per skill, each the skill's report on these files:

| Skill | Request | Answer |
|---|---|---|
| `meta-ad-library-competitor-teardown` | Break down Brightleaf Home's ads | [real-run-teardown.md](real-run-teardown.md) |
| `meta-ad-library-angle-map` | Map angles and offers of the three brands | [real-run-angle-map.md](real-run-angle-map.md) |
| `meta-ad-library-creative-brief` | Brief three new ads for a dish soap brand from the long-running ads | [real-run-creative-brief.md](real-run-creative-brief.md) |
| `meta-ad-library-longevity-tracker` | Compare the two captures | [real-run-longevity.md](real-run-longevity.md) |

Codex reran all four workflows on 2026-12-01 using the sample requests and checked counts and ages with `tests/<skill>/expected.py`. Each skill's `runs.md` records the inputs and results. The connected workflow is illustrated with the same sample data.
