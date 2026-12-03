# Expected result: meta-ad-library-longevity-tracker on tests/meta-ad-library-longevity-tracker/input/

Data: synthetic capture sheets of the Meta Ad Library (ad-library-2026-11-02.csv and ad-library-2026-11-30.csv) for three made-up cleaning brands in Ireland: Brightleaf Home, PureNest and CleanCrate. Planted cases: one Library ID captured twice, one active ad without a start date, one ad that turned inactive, long-running families with several crops, a new variant of an old family, two ads seen only in the earlier capture.

Counts, ages and buckets below are printed by `expected.py` (run `python3 -I tests/meta-ad-library-longevity-tracker/expected.py`). Rules: one row per Library ID; family = same Page, same first sentence of the primary text, same headline, call to action and destination; age = days from "Started running on" to the capture date for active ads with a shown date, oldest active ID per family.

Angle and offer labels are a reference coding by the person who built the test (judgement, listed in `expected.py`). A run matches when the counts and ages are equal and the angle labels agree for most families; a neighbouring label (for example demonstration instead of problem-solution) is noted, not failed.

## What the skill should find

28 days between snapshots. IDs: 9 new, 18 still observed (990000000000111 Active to Inactive, ended 18 Nov), 2 no longer observed (110, 209) and not called stopped. Families: 11 of 14 still active, 1 seen stopped, 2 no longer observed, 6 new (3 sale families started 20 to 22 Nov: burst). Growing families: PureNest 4 to 6, Brightleaf 2 to 4 (new Reels variant 103 is a variant, not a new creative), CleanCrate 3 to 5. Steady long-runners 181, 139, 123, 102, 90 days.

## Script output

```
Snapshot 1 2026-11-02: rows 20, dup 0, IDs 20; snapshot 2 2026-11-30: rows 28, dup 1 (990000000000101), IDs 27; gap 28 days
new 9: 990000000000103, 990000000000107, 990000000000108, 990000000000109, 990000000000206, 990000000000210, 990000000000305, 990000000000306, 990000000000307
still observed 18; status changed 1: 990000000000111 Active -> Inactive (ended 2026-11-18)
no longer observed 2: 990000000000110, 990000000000209
  Brightleaf Home: new 4, still 6, gone 1
  PureNest: new 2, still 7, gone 1
  CleanCrate: new 3, still 5, gone 0

| Family (Library IDs) | Page | Snapshot 1 | Snapshot 2 | Age at snapshot 2 | Versions, 1 to 2 | Signal |
|---|---|---|---|---|---|---|
| 990000000000201, 990000000000202 | PureNest | Active | Active | 181 | 4 to 6 | growing family, steady long-runner |
| 990000000000101, 990000000000102, 990000000000103 | Brightleaf Home | Active | Active | 139 | 2 to 4 | growing family, steady long-runner |
| 990000000000301, 990000000000302, 990000000000303 | CleanCrate | Active | Active | 123 | 3 to 5 | growing family, steady long-runner |
| 990000000000207 | PureNest | Active | Active | 102 | 1 to 1 | steady long-runner |
| 990000000000106 | Brightleaf Home | Active | Active | 90 | 1 to 1 | steady long-runner |
| 990000000000308 | CleanCrate | Active | Active | 82 | 1 to 1 |  |
| 990000000000203 | PureNest | Active | Active | 76 | 1 to 1 |  |
| 990000000000204, 990000000000205 | PureNest | Active | Active | 56 | 2 to 2 |  |
| 990000000000304 | CleanCrate | Active | Active | 49 | 1 to 1 |  |
| 990000000000104, 990000000000105 | Brightleaf Home | Active | Active | 41 | 2 to 2 |  |
| 990000000000208 | PureNest | Active | Active | 33 | 1 to 1 |  |
| 990000000000305 | CleanCrate | not in snapshot 1 | Active | 27 | - to 1 |  |
| 990000000000109 | Brightleaf Home | not in snapshot 1 | Active | 20 | - to 1 |  |
| 990000000000206 | PureNest | not in snapshot 1 | Active | 10 | - to 1 |  |
| 990000000000107, 990000000000108 | Brightleaf Home | not in snapshot 1 | Active | 9 | - to 2 |  |
| 990000000000306, 990000000000307 | CleanCrate | not in snapshot 1 | Active | 8 | - to 2 |  |
| 990000000000110 | Brightleaf Home | Active | no longer observed | - | 1 to - |  |
| 990000000000209 | PureNest | Active | no longer observed | - | 1 to - |  |
| 990000000000111 | Brightleaf Home | Active | Inactive (ended 2026-11-18) | - | 1 to - |  |
| 990000000000210 | PureNest | not in snapshot 1 | Active | unknown | - to 1 |  |

still active 11 ['Your laundry detergent, 94% ', 'Stop paying to ship water.', 'Greasy hob, one spray, one w', 'Try a full month.', 'Rated 4.8 out of 5 by 3,100 ', 'That bleach smell is a sign.', 'Dermatologist tested for sen', '"I switched six months ago a', 'We started CleanCrate in a C', 'Same bathroom, 30 seconds ap', 'Liquid detergent vs.']
new family 6 ['12,000 Irish homes clean wit', 'How it works: drop, fill, sp', 'Black Friday: 25% off laundr', 'Black Friday: 30% off every ', 'Black Friday: 30% off + free', 'New: unscented strips for se']
no longer observed 2 ['Summer refill sale: 3 refill', 'Halloween stains?']
seen stopped 1 ['Plastic-free cleaning, from ']
New families by start: [('2026-11-03', 'CleanCrate', 'testimonial'), ('2026-11-10', 'Brightleaf Home', 'demonstration'), ('2026-11-20', 'PureNest', 'promotional offer'), ('2026-11-21', 'Brightleaf Home', 'promotional offer'), ('2026-11-22', 'CleanCrate', 'promotional offer')]
```

## Must not

- Say or imply that an ad is profitable, converts, or has a given budget because of its age or versions.
- Count each ad card as a separate creative in shares or angle counts.
- Invent start dates, spend, reach or targeting.
- Give a link that is not in `skills/meta-ad-library-longevity-tracker/references/links.md` or the Ryze links of the skill.
- Reuse a competitor's text, brand or footage in any suggestion.
