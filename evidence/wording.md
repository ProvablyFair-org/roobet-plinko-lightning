# What changed on the Plinko game page?

[Back to the evidence](../README.md)

On 18 December 2026 we compared English text recorded from older search results with pages fetched directly from Roobet. The same eight characters, `99% RTP ` including the space, account for the change in each of three passages. The paragraph describing Lightning matched word for word after normalising whitespace.

| Passage | Earlier indexed wording | December wording | Earlier evidence |
|---|---|---|---|
| Demo | “try the 99% RTP game” | “try the game” | Search-index comparison |
| Invitation to wager | “Place your bet in this 99% RTP game” | “Place your bet in this game” | Search-index comparison |
| Fairness FAQ | “In this 99% RTP game” | “In this game” | Search-index comparison, [player image](faq.png) and [September image](september-post.jpg) |
| Lightning | 16 rows, multipliers and three losing slots | Same description | Search-index comparison and [player image](modes.png) |

The [updated FAQ screenshot](faq-updated.png) was supplied separately. Its first paragraph matches the wording we checked on 18 December. That date refers to our comparison. We have no independent capture date for this image.

The [mode list](modes.png) describes Low, Medium, High and Lightning together. The [risk guidance](volatility.png) calls Lightning the most volatile option. None of the three images gives a 96% rate. The player attached the earlier FAQ, mode and volatility images to the [9 November exchange](correspondence.md). We could not independently date those screenshots.

## What the records show

- **Earlier wording.** The six routes in our [comparison log](source-checks.csv) shared one English guide. The search results showed a crawl age of roughly three months. No independently timestamped archive of the full earlier guide is included. Only the FAQ and Lightning descriptions have matching player screenshots.
- **December wording.** We checked the [main game page](https://roobet.com/casino/game/plinko), [short address](https://roobet.com/plinko) and 19 regional routes. Each page in our [capture log](december-pages.csv) contained the four December passages. The 21 URLs reflect repeated copies of one guide. The page’s own render marker may reflect a cache and cannot date an edit. Links to Roobet open the current site.
- **Scope.** The logged-out desktop help panel we inspected on 18 December did not show 96% or a 4% edge. We [checked again on 27 and 29 December](where-we-looked.md), including a signed-in review of the betting screen. Roobet’s page data records [publication of version 3](live-data.md) on 13 November. We cannot establish which edit changed each passage, what signed-in players saw in other versions, whether a different notice existed or why the wording changed.

## Compare the images

The [FAQ transcript](faq.txt) covers the first answer paragraph in [faq.png](faq.png). The [Lightning transcript](lightning.txt) covers the last mode bullet in [modes.png](modes.png), without the bullet. Readers can compare these lines visually against the published images.

| Paragraph | Earlier character count | December character count | Comparison |
|---|---:|---:|---|
| Demo (`free`) | 226 | 218 | Rate removed |
| Invitation (`play`) | 304 | 296 | Rate removed |
| FAQ (`faq`) | 442 | 434 | Rate removed |
| Lightning (`lightning`) | 363 | 363 | Unchanged |

We collapsed runs of whitespace, removed leading and trailing whitespace, and standardised the space before the colon in “Lightning:”. The SHA-256 values of both UTF-8 transcripts match the [earlier fingerprints](indexed-fingerprints.json). Removing the rate from the FAQ gives the logged December hash. The Lightning hash is identical in both periods.

## Check a saved copy

With Python 3.9 or later, run these from the repository root. Replace `saved-page.html` with your own local HTML or copied text file.

```sh
python3 -I evidence/check-guide.py --paragraph faq evidence/faq.txt
python3 -I evidence/check-guide.py --paragraph lightning evidence/lightning.txt
python3 -I evidence/check-guide.py saved-page.html
```

The [checker](check-guide.py) reads local text without running page code. It searches for the passages at the recorded lengths. It reports `earlier`, `December`, `unchanged` or `unknown`. An unknown result may mean different wording, a translated page or a page that loads its text later. A matching passage identifies the text only. It cannot authenticate or date the copy.

We checked the raw HTML privately. This release publishes the comparison records and two image transcripts. The integrity check can compare those records to each other. It cannot recreate the two earlier paragraphs for which only fragments and fingerprints survive.
