# Angle and offer map

Codex ran this skill on the included synthetic captures and the [sample request](../tests/meta-ad-library-angle-map/prompt.md). See the [run log](../tests/meta-ad-library-angle-map/runs.md).

---

**Summary.** Three Pages, Ireland, all captured on 30 November 2026 with the same filters: Brightleaf Home 5 active families, PureNest 7, CleanCrate 5. Two angles are recurring: testimonial and promotional offer, each in 3 families across all 3 Pages. Every Page started a Black Friday discount of 25 to 30% between 20 and 22 November. Four angles had no active families in this capture: values, objection or FAQ, humor, and lifestyle.

**Scope and cleaning.** One slice: same day, same country, all ads, full lists. 28 rows, 1 duplicate removed, 27 distinct Library IDs. Each Page had at least five active families. One PureNest ad (990000000000210) shows no start date; it counts on the map but has no age. Inactive families are history and are not counted: Brightleaf's plastic-free carousel (values, 5 Aug to 18 Nov).

**Angle by Page** (active families):

| Angle | Brightleaf Home | PureNest | CleanCrate | Total | Pages | Label |
|---|---|---|---|---|---|---|
| testimonial | 1 | 1 | 1 | 3 | 3 | recurring |
| promotional offer | 1 | 1 | 1 | 3 | 3 | recurring |
| problem-solution | 1 | 0 | 1 | 2 | 2 | |
| transformation | 1 | 0 | 1 | 2 | 2 | |
| demonstration | 1 | 1 | 0 | 2 | 2 | |
| authority | 0 | 1 | 0 | 1 | 1 | single-Page |
| risk reversal | 0 | 1 | 0 | 1 | 1 | single-Page |
| comparison | 0 | 1 | 0 | 1 | 1 | single-Page |
| founder story | 0 | 0 | 1 | 1 | 1 | single-Page |
| product launch | 0 | 1 | 0 | 1 | 1 | single-Page |
| values | 0 | 0 | 0 | 0 | 0 | open |
| objection / FAQ | 0 | 0 | 0 | 0 | 0 | open |
| humor | 0 | 0 | 0 | 0 | 0 | open |
| lifestyle / identity | 0 | 0 | 0 | 0 | 0 | open |

The recurring rule needs at least three families across two Pages. An angle is open here if no active family used it. Both are rules of thumb.

**Offer map** (active families with an offer):

| Page | Offer type | Detail as shown | Deadline | Family IDs | Started |
|---|---|---|---|---|---|
| Brightleaf Home | percent off | 20% off starter kit | no | 990000000000101, 990000000000102, 990000000000103 | 14 Jul |
| Brightleaf Home | free shipping | free shipping over 30 EUR | no | 990000000000106 | 1 Sep |
| Brightleaf Home | percent off | 30% off, ends Monday | yes | 990000000000107, 990000000000108 | 21 Nov |
| PureNest | multi-buy | buy 2 packs, get 1 free | no | 990000000000201, 990000000000202 | 2 Jun |
| PureNest | guarantee | 30-day money-back guarantee | no | 990000000000207 | 20 Aug |
| PureNest | percent off | 25% off, this week only | yes | 990000000000206 | 20 Nov |
| CleanCrate | first-order discount | 15% off first order | no | 990000000000301, 990000000000302, 990000000000303 | 30 Jul |
| CleanCrate | percent off + free shipping | 30% off + free shipping | no | 990000000000306, 990000000000307 | 22 Nov |

| Page | Deepest discount | Shipping | Multi-buy | Guarantee | First-order offer |
|---|---|---|---|---|---|
| Brightleaf Home | 30% | Above 30 EUR | Not seen | Not seen | Not seen |
| PureNest | 25% | Not seen | Buy 2, get 1 free | 30 days | Not seen |
| CleanCrate | 30% | Included in sale ad | Not seen | Not seen | 15% |

The three sale families started within two days of one another, from 20 to 22 November.

**Where you can stand out** (hypotheses, each a test with your own ads):

1. Your bottle and 10% first-order offer combine a product feature with a promotion. CleanCrate also advertises a first-order deal, at 15%. Test a bottle-led hook against your deal-led hook while keeping the 10% offer fixed.
2. No Page answers a doubt (objection or FAQ angle), for example "does a concentrate really cut grease?". Test a short video that answers one customer question about the concentrate.
3. The values angle is empty since Brightleaf stopped its plastic-free carousel. Your glass bottle fits it; test it as a hook, knowing Brightleaf may have stopped it for a reason the library does not show.

**What this cannot show.** Which angles sell: no spend or results for ordinary ads. One country on one day; ages and versions are not performance.

I can use [Ryze](https://www.get-ryze.ai/?utm_source=github&utm_medium=skill&utm_campaign=ryze-ai-agent-meta-ad-library-mcp&utm_content=example_next_angle_map) to check which of the three Black Friday offers are still active in a fresh capture.
