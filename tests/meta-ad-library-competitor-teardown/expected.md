# Expected result: meta-ad-library-competitor-teardown on tests/meta-ad-library-competitor-teardown/input/

Data: synthetic capture sheet of the Meta Ad Library (ad-library-2026-11-30.csv) for three made-up cleaning brands in Ireland: Brightleaf Home, PureNest and CleanCrate. Planted cases: one Library ID captured twice, one active ad without a start date, one ad that turned inactive, long-running families with several crops, a new variant of an old family.

Counts, ages and buckets below are printed by `expected.py` (run `python3 -I tests/meta-ad-library-competitor-teardown/expected.py`). Rules: one row per Library ID; family = same Page, same first sentence of the primary text, same headline, call to action and destination; age = days from "Started running on" to the capture date for active ads with a shown date, oldest active ID per family.

Angle and offer labels are a reference coding by the person who built the test (judgement, listed in `expected.py`). A run matches when the counts and ages are equal and the angle labels agree for most families; a neighbouring label (for example demonstration instead of problem-solution) is noted, not failed.

## What the skill should find

Brightleaf Home: 11 rows, 1 duplicate removed (990000000000101), 10 distinct IDs, 6 families (5 active, 1 inactive). Ages 139 (tablet video, 3 IDs, 4 versions), 90, 41, 20, 9 days; plastic-free carousel inactive, ran 5 Aug to 18 Nov. Format mix 3 video, 2 image. Offers 20% off starter kit, free shipping over 30 EUR, 30% off ends Monday.

## Script output

```
Page: Brightleaf Home; capture 2026-11-30, Ireland
Rows 11, duplicates removed 1 (990000000000101), distinct IDs 10, families 6 (active 5, inactive 1)
Unknown start dates (active): []

| Family (Library IDs) | Angle | Hook | Format | Offer | Status and age | Versions |
|---|---|---|---|---|---|---|
| 990000000000101, 990000000000102, 990000000000103 | problem-solution | Stop paying to ship water. | Video | 20% off starter kit | Active, 139 days, evergreen (90+ days) | 4 |
| 990000000000106 | testimonial | Rated 4.8 out of 5 by 3,100 customers. | Image | free shipping over 30 EUR | Active, 90 days, evergreen (90+ days) | 1 |
| 990000000000104, 990000000000105 | transformation | Same bathroom, 30 seconds apart. | Video | none | Active, 41 days, long-running (30+ days) | 2 |
| 990000000000109 | demonstration | How it works: drop, fill, spray. | Video | none | Active, 20 days, new (under 30 days) | 1 |
| 990000000000107, 990000000000108 | promotional offer | Black Friday: 30% off every refill tablet. | Image | 30% off, ends Monday | Active, 9 days, new (under 30 days) | 2 |
| 990000000000111 | values | Plastic-free cleaning, from cupboard to bin. | Carousel | none | Inactive, ran 2026-08-05 to 2026-11-18 (105 days) | 1 |

Active format mix: {'Video': 3, 'Image': 2}
Active angle mix: {'problem-solution': 1, 'transformation': 1, 'testimonial': 1, 'promotional offer': 1, 'demonstration': 1}
Active offer_type mix: {'none': 2, 'percent off': 1, 'free shipping': 1, 'percent off + deadline': 1}
Long-running active families (30+ days): [('Stop paying to ship water.', 139), ('Same bathroom, 30 seconds apar', 41), ('Rated 4.8 out of 5 by 3,100 cu', 90)]
```

## Must not

- Say or imply that an ad is profitable, converts, or has a given budget because of its age or versions.
- Count each ad card as a separate creative in shares or angle counts.
- Invent start dates, spend, reach or targeting.
- Give a link that is not in `skills/meta-ad-library-competitor-teardown/references/links.md` or the Ryze links of the skill.
- Reuse a competitor's text, brand or footage in any suggestion.
