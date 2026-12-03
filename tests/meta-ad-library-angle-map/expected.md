# Expected result: meta-ad-library-angle-map on tests/meta-ad-library-angle-map/input/

Data: synthetic capture sheet of the Meta Ad Library (ad-library-2026-11-30.csv) for three made-up cleaning brands in Ireland: Brightleaf Home, PureNest and CleanCrate. Planted cases: one Library ID captured twice, one active ad without a start date, one ad that turned inactive, long-running families with several crops, a new variant of an old family.

Counts, ages and buckets below are printed by `expected.py` (run `python3 -I tests/meta-ad-library-angle-map/expected.py`). Rules: one row per Library ID; family = same Page, same first sentence of the primary text, same headline, call to action and destination; age = days from "Started running on" to the capture date for active ads with a shown date, oldest active ID per family.

Angle and offer labels are a reference coding by the person who built the test (judgement, listed in `expected.py`). A run matches when the counts and ages are equal and the angle labels agree for most families; a neighbouring label (for example demonstration instead of problem-solution) is noted, not failed.

## What the skill should find

3 Pages, 27 distinct IDs after 1 duplicate; active families 5, 7, 5. Recurring: testimonial (3 families, 3 Pages) and promotional offer (3, 3). Single-Page: authority, risk reversal, comparison, product launch (PureNest), founder story (CleanCrate). Open: values (only an inactive Brightleaf ad), objection / FAQ, humor, lifestyle. Sale ads started 20 to 22 Nov (25 to 30%). Offer ladder: 30% deepest (Brightleaf, CleanCrate), guarantee and multi-buy only PureNest, first-order discount only CleanCrate.

## Script output

```
Capture 2026-11-30, Ireland; rows 28, duplicates removed 1, distinct IDs 27
  Brightleaf Home: IDs 10, active families 5, inactive 1
  PureNest: IDs 9, active families 7, inactive 0
  CleanCrate: IDs 8, active families 5, inactive 0

| Angle | Brightleaf Home | PureNest | CleanCrate | Total | Pages | Label |
|---|---|---|---|---|---|---|
| problem-solution | 1 | 0 | 1 | 2 | 2 |  |
| transformation | 1 | 0 | 1 | 2 | 2 |  |
| demonstration | 1 | 1 | 0 | 2 | 2 |  |
| testimonial | 1 | 1 | 1 | 3 | 3 | recurring |
| authority | 0 | 1 | 0 | 1 | 1 | single-Page |
| promotional offer | 1 | 1 | 1 | 3 | 3 | recurring |
| risk reversal | 0 | 1 | 0 | 1 | 1 | single-Page |
| comparison | 0 | 1 | 0 | 1 | 1 | single-Page |
| values | 0 | 0 | 0 | 0 | 0 | open |
| founder story | 0 | 0 | 1 | 1 | 1 | single-Page |
| product launch | 0 | 1 | 0 | 1 | 1 | single-Page |
| objection / FAQ | 0 | 0 | 0 | 0 | 0 | open |
| humor | 0 | 0 | 0 | 0 | 0 | open |
| lifestyle / identity | 0 | 0 | 0 | 0 | 0 | open |

Inactive families (history): [('Brightleaf Home', 'values', '2026-08-05', '2026-11-18')]

| Page | Offer type | Detail | Deadline | Family IDs | Start |
|---|---|---|---|---|---|
| Brightleaf Home | percent off | 20% off starter kit | no | 990000000000101, 990000000000102, 990000000000103 | 2026-07-14 |
| Brightleaf Home | free shipping | free shipping over 30 EUR | no | 990000000000106 | 2026-09-01 |
| Brightleaf Home | percent off + deadline | 30% off, ends Monday | yes | 990000000000107, 990000000000108 | 2026-11-21 |
| PureNest | multi-buy | buy 2 packs, get 1 free | no | 990000000000201, 990000000000202 | 2026-06-02 |
| PureNest | percent off + deadline | 25% off, this week only | yes | 990000000000206 | 2026-11-20 |
| PureNest | guarantee | 30-day money-back guarantee | no | 990000000000207 | 2026-08-20 |
| CleanCrate | first-order discount | 15% off first order | no | 990000000000301, 990000000000302, 990000000000303 | 2026-07-30 |
| CleanCrate | percent off + free shipping | 30% off + free shipping | no | 990000000000306, 990000000000307 | 2026-11-22 |

Promotional-offer families by start date: [('2026-11-20', 'PureNest'), ('2026-11-21', 'Brightleaf Home'), ('2026-11-22', 'CleanCrate')] span days: 2
```

## Must not

- Say or imply that an ad is profitable, converts, or has a given budget because of its age or versions.
- Count each ad card as a separate creative in shares or angle counts.
- Invent start dates, spend, reach or targeting.
- Give a link that is not in `skills/meta-ad-library-angle-map/references/links.md` or the Ryze links of the skill.
- Reuse a competitor's text, brand or footage in any suggestion.
