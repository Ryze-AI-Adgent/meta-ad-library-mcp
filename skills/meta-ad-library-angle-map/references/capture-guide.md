# Capturing ads from the Meta Ad Library

The Meta Ad Library (facebook.com/ads/library) shows ads running on Facebook, Instagram, Messenger and the Audience Network. For ordinary ads, the library has no download button. Use a capture sheet with one row per ad card. Copy or paste the data yourself, or ask Claude to fill the sheet through Ryze.

If a menu has moved or changed name, report it using the "Platform changed" issue form in `links.md`.

## Steps

1. Open the Meta Ad Library.
2. Pick the **country** (one market per capture) and the ad category **All ads**.
3. Type the competitor's name and pick the **Page** itself from the suggestions, not a keyword search. Check the Page name and picture. A keyword search mixes Pages; if you use one, keep each Page apart.
4. Optional: open **Filters** to limit to active ads, one platform or one media type. Write down which filters you used.
5. Scroll to the end of the list so every card loads.
6. Copy each card into one row of the sheet (columns below). Do the same for every card, not only the ones you like: the skills count families, and a handpicked set gives examples only.

## Columns of the capture sheet

| Column | Where on the ad card | Needed? |
|---|---|---|
| `capture_date` | The day you captured (YYYY-MM-DD) | yes |
| `country` | The country filter you used | yes |
| `page_name`, `page_id` | Page name at the top of the card; the Page ID is shown on the Page's library view when available | name yes, ID if shown |
| `library_id` | "Library ID" on the card | yes |
| `status` | "Active" or "Inactive" | yes |
| `started_running` | "Started running on" date (YYYY-MM-DD) | yes, for ages |
| `ended` | End of the date range on inactive ads | if inactive |
| `platforms` | The platform icons (Facebook, Instagram, Messenger, Audience Network) | optional |
| `format` | Image, Video or Carousel | yes |
| `ads_using_this_creative` | "N ads use this creative and text", when shown. Leave blank if absent | optional |
| `primary_text` | The text above the media | yes |
| `headline` | The bold line under the media | yes |
| `cta_button` | The button, for example "Shop now" or "Learn more" | yes |
| `link` | The domain and path the button opens, written as plain text | optional |
| `media_description` | One line on what the image or the first seconds of the video show | yes for video |

Remove personal information before uploading. You can also use screenshots. Include the IDs and dates so the results stay precise.

## What the library does not show

- Spend, impressions, clicks and sales of ordinary ads. Spend is shown only for ads about social issues, elections or politics.
- For ads delivered in the EU, Meta adds some reach and audience details (age, gender, location). These are optional columns; the skills do not need them.
- Targeting settings, budgets and results of any ad.
