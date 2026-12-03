# Longevity tracker

Codex ran this skill on the included synthetic captures and the [sample request](../tests/meta-ad-library-longevity-tracker/prompt.md). See the [run log](../tests/meta-ad-library-longevity-tracker/runs.md).

---

**Summary.** Three Pages, Ireland, snapshots on 2 and 30 November 2026, 28 days apart. Library IDs: 9 new, 18 still observed (1 of them changed from Active to Inactive), 2 no longer observed. Of the 14 families active on 2 November, 11 are still active, 1 was seen stopped and 2 are no longer observed. 6 new families appeared, 3 of them Black Friday sale ads that started within 2 days of each other. The three oldest families all gained versions: each competitor is adding more of its long-running video.

**Scope and cleaning.** Both snapshots: same country, all ads, full lists, same filters. Snapshot 1: 20 rows, 20 IDs. Snapshot 2: 28 rows, 1 duplicate removed (990000000000101), 27 IDs. One new PureNest ad (990000000000210) shows no start date; its age is unknown.

**ID buckets.**

| Page | New | Still observed | No longer observed |
|---|---|---|---|
| Brightleaf Home | 4 | 6 | 1 |
| PureNest | 2 | 7 | 1 |
| CleanCrate | 3 | 5 | 0 |
| **Total** | **9** | **18** | **2** |

- New: 990000000000103, 990000000000107, 990000000000108, 990000000000109, 990000000000206, 990000000000210, 990000000000305, 990000000000306 and 990000000000307. ID 990000000000103 is a Reels cut of an old family.
- Status changed: 990000000000111 (Brightleaf, plastic-free carousel) Active to Inactive, ended 18 November. This is the only ad seen stopped.
- No longer observed: 990000000000110 and 990000000000209. Their current status is unknown.

**Family table**, longest-running first (age at 30 November; versions = the larger of live IDs and "ads use this creative and text"):

| Family (Library IDs) | Page | Snapshot 1 | Snapshot 2 | Age at snapshot 2 | Versions, 1 to 2 | Signal |
|---|---|---|---|---|---|---|
| 990000000000201, 990000000000202 | PureNest | Active | Active | 181 | 4 to 6 | growing family, steady long-runner |
| 990000000000101, 990000000000102, 990000000000103 | Brightleaf Home | Active | Active | 139 | 2 to 4 | growing family, steady long-runner |
| 990000000000301, 990000000000302, 990000000000303 | CleanCrate | Active | Active | 123 | 3 to 5 | growing family, steady long-runner |
| 990000000000207 | PureNest | Active | Active | 102 | 1 to 1 | steady long-runner |
| 990000000000106 | Brightleaf Home | Active | Active | 90 | 1 to 1 | steady long-runner |
| 990000000000308 | CleanCrate | Active | Active | 82 | 1 to 1 | |
| 990000000000203 | PureNest | Active | Active | 76 | 1 to 1 | |
| 990000000000204, 990000000000205 | PureNest | Active | Active | 56 | 2 to 2 | |
| 990000000000304 | CleanCrate | Active | Active | 49 | 1 to 1 | |
| 990000000000104, 990000000000105 | Brightleaf Home | Active | Active | 41 | 2 to 2 | |
| 990000000000208 | PureNest | Active | Active | 33 | 1 to 1 | |
| 990000000000305 | CleanCrate | Absent | Active | 27 | - to 1 | new family |
| 990000000000109 | Brightleaf Home | Absent | Active | 20 | - to 1 | new family |
| 990000000000206 | PureNest | Absent | Active | 10 | - to 1 | new family |
| 990000000000107, 990000000000108 | Brightleaf Home | Absent | Active | 9 | - to 2 | new family |
| 990000000000306, 990000000000307 | CleanCrate | Absent | Active | 8 | - to 2 | new family |
| 990000000000111 | Brightleaf Home | Active | Inactive (ended 18 Nov) | ran 105 days | 1 to - | stopped |
| 990000000000110 | Brightleaf Home | Active | no longer observed | - | 1 to - | |
| 990000000000209 | PureNest | Active | no longer observed | - | 1 to - | |
| 990000000000210 | PureNest | Absent | Active | unknown | - to 1 | new family |

A growing family was active in both captures and gained versions. A steady long-runner was active in both and at least 90 days old at the second capture. These are rules of thumb.

**New families** (6), including five confirmed launches and one with an unknown start:

| Started | Page | Angle | Library IDs |
|---|---|---|---|
| 3 Nov | CleanCrate | testimonial ("12,000 Irish homes") | 990000000000305 |
| 10 Nov | Brightleaf Home | demonstration ("drop, fill, spray") | 990000000000109 |
| 20 Nov | PureNest | promotional offer (25% off, this week only) | 990000000000206 |
| 21 Nov | Brightleaf Home | promotional offer (30% off, ends Monday) | 990000000000107, 990000000000108 |
| 22 Nov | CleanCrate | promotional offer (30% off + free shipping) | 990000000000306, 990000000000307 |
| unknown | PureNest | product launch ("unscented strips") | 990000000000210 |

Burst: three sale families from three Pages started within 2 days (20 to 22 November). No quick stops appeared in the second capture.

**What this cannot show.** Spend or results; why an ad stopped; whether the two missing ads ended. One country.

I can use [Ryze](https://www.get-ryze.ai/?utm_source=github&utm_medium=skill&utm_campaign=ryze-ai-agent-meta-ad-library-mcp&utm_content=example_next_longevity_tracker) to check whether the three sale families are still active at the next capture.
