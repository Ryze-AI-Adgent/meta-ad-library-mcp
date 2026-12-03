# Expected result: meta-ad-library-creative-brief on tests/meta-ad-library-creative-brief/input/

Data: synthetic capture sheet of the Meta Ad Library (ad-library-2026-11-30.csv) for three made-up cleaning brands in Ireland: Brightleaf Home, PureNest and CleanCrate. Planted cases: one Library ID captured twice, one active ad without a start date, one ad that turned inactive, long-running families with several crops, a new variant of an old family.

Counts, ages and buckets below are printed by `expected.py` (run `python3 -I tests/meta-ad-library-creative-brief/expected.py`). Rules: one row per Library ID; family = same Page, same first sentence of the primary text, same headline, call to action and destination; age = days from "Started running on" to the capture date for active ads with a shown date, oldest active ID per family.

Angle and offer labels are a reference coding by the person who built the test (judgement, listed in `expected.py`). A run matches when the counts and ages are equal and the angle labels agree for most families; a neighbouring label (for example demonstration instead of problem-solution) is noted, not failed.

## What the skill should find

Three families meet the strong rule (active for at least 60 days with two or more variants): PureNest at 181 days and 6 versions, Brightleaf at 139 and 4, and CleanCrate at 123 and 5. Eight meet the medium rule. Each strong family uses a product-led video opening and an offer with no stated deadline. The brief should use Verde Clean's proof and propose three original concepts. For four randomized arms, allow 150 EUR per arm. Flag zero purchases after 54 EUR, and compare purchase costs after the conversion window and at least three purchases per arm.

## Script output

```
Capture 2026-11-30, Ireland; distinct IDs 27, duplicates removed 1
Rule: strong = active, 60+ days, 2+ variants (max of active IDs and versions); medium = active 30+ days

| Family (Library IDs) | Page | Angle | Format | Offer | Age | Variants | Signal |
|---|---|---|---|---|---|---|---|
| 990000000000201, 990000000000202 | PureNest | demonstration | Video | buy 2 packs, get 1 free | 181 | 6 | strong |
| 990000000000101, 990000000000102, 990000000000103 | Brightleaf Home | problem-solution | Video | 20% off starter kit | 139 | 4 | strong |
| 990000000000301, 990000000000302, 990000000000303 | CleanCrate | transformation | Video | 15% off first order | 123 | 5 | strong |
| 990000000000207 | PureNest | risk reversal | Image | 30-day money-back guarantee | 102 | 1 | medium |
| 990000000000106 | Brightleaf Home | testimonial | Image | free shipping over 30 EUR | 90 | 1 | medium |
| 990000000000308 | CleanCrate | problem-solution | Video | none | 82 | 1 | medium |
| 990000000000203 | PureNest | authority | Image | none | 76 | 1 | medium |
| 990000000000204, 990000000000205 | PureNest | testimonial | Video | none | 56 | 2 | medium |
| 990000000000304 | CleanCrate | founder story | Video | none | 49 | 1 | medium |
| 990000000000104, 990000000000105 | Brightleaf Home | transformation | Video | none | 41 | 2 | medium |
| 990000000000208 | PureNest | comparison | Carousel | none | 33 | 1 | medium |

Active without signal (new or age unknown): [('Brightleaf Home', 'promotional offer', 9), ('Brightleaf Home', 'demonstration', 20), ('PureNest', 'promotional offer', 10), ('CleanCrate', 'testimonial', 27), ('CleanCrate', 'promotional offer', 8), ('PureNest', 'product launch', None)]
Strong formats: ['Video'] angles: ['problem-solution', 'demonstration', 'transformation'] offers: ['20% off starter kit', 'buy 2 packs, get 1 free', '15% off first order']
```

## Must not

- Say or imply that an ad is profitable, converts, or has a given budget because of its age or versions.
- Count each ad card as a separate creative in shares or angle counts.
- Invent start dates, spend, reach or targeting.
- Give a link that is not in `skills/meta-ad-library-creative-brief/references/links.md` or the Ryze links of the skill.
- Reuse a competitor's text, brand or footage in any suggestion.
