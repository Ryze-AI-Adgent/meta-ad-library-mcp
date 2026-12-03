# Competitor teardown

Codex ran this skill on the included synthetic captures and the [sample request](../tests/meta-ad-library-competitor-teardown/prompt.md). See the [run log](../tests/meta-ad-library-competitor-teardown/runs.md).

---

**Summary.** Brightleaf Home (Page 104400000000001), Ireland, captured 30 November 2026. 11 rows, 10 distinct Library IDs, 6 creative families: 5 active, 1 inactive. Video accounts for 3 of 5 active families. The oldest is the "Stop paying to ship water" tablet video at 139 days, with 3 active Library IDs and a card count of 4 versions. Its offers are a standing 20% off the starter kit, free shipping over 30 EUR, and a 30% Black Friday sale that started 9 days ago.

**Scope and cleaning.** Full capture, all ads, one country. One duplicate row removed (Library ID 990000000000101 was captured twice). No active ad without a start date.

| Family (Library IDs) | Angle | Hook (short quote) | Format | Offer | Status and age | Versions |
|---|---|---|---|---|---|---|
| 990000000000101, 990000000000102, 990000000000103 | problem-solution | "Stop paying to ship water." | Video | 20% off starter kit | Active, 139 days, evergreen | 4 |
| 990000000000106 | testimonial | "Rated 4.8 out of 5 by 3,100 customers." | Image | free shipping over 30 EUR | Active, 90 days, evergreen | 1 |
| 990000000000104, 990000000000105 | transformation | "Same bathroom, 30 seconds apart." | Video | none | Active, 41 days, long-running | 2 |
| 990000000000109 | demonstration | "How it works: drop, fill, spray." | Video | none | Active, 20 days, new | 1 |
| 990000000000107, 990000000000108 | promotional offer | "Black Friday: 30% off every refill tablet." | Image | 30% off, ends Monday | Active, 9 days, new | 2 |
| 990000000000111 | values | "Plastic-free cleaning, from cupboard to bin." | Carousel | none | Inactive, ran 5 Aug to 18 Nov 2026 (105 days) | 1 |

Age = days from "Started running on" to the capture date, oldest active ID per family. Long-running at 30 days or more, evergreen at 90 or more (rules of thumb). Age measures time in the library. It cannot establish results.

**Pattern.**

- Format: 3 video, 2 image among the 5 active families. The only carousel stopped on 18 November.
- Angles: each active family has a different angle (problem-solution, testimonial, transformation, demonstration, promotional offer). Each accounts for 20% of the active families.
- What it leans on: the tablet video family. It is the oldest, has the most live crops (Feed, Stories, a Reels cut added on 12 November) and the highest version count.
- Proof: a rating with a customer count (4.8 from 3,100) and a visible before and after. No expert or test claim.
- Offers: a percent discount on the entry product, a free shipping threshold, and a deadline sale. No guarantee and no bundle.
- Stopped: the plastic-free carousel (values angle) after 105 days. That can be a planned end; the library does not say why.

**Takeaways for your dish soap concentrate** (hypotheses to test with your own ads):

1. Test a short video that shows the concentrate working in the first frame, the way Brightleaf's tablet video does (IDs 990000000000101, 990000000000102 and 990000000000103). Use your own product action, not a tablet fizz.
2. Test an entry offer on your starter bottle against no offer. The starter kit ad offers 20% off (990000000000101). The Black Friday family offers 30% off (990000000000107).
3. Brightleaf shows no guarantee. If you can offer one, a risk-reversal ad is a point of difference against this competitor. For full briefs, use `meta-ad-library-creative-brief`.

**What this cannot show.** Brightleaf's spend, results and targeting: the library does not show them for ordinary ads. This is one market on one day.

I can use [Ryze](https://www.get-ryze.ai/?utm_source=github&utm_medium=skill&utm_campaign=ryze-ai-agent-meta-ad-library-mcp&utm_content=example_next_competitor_teardown) to check next month which of these five active families are still running.
