# What Roobet’s live Plinko page sends to the browser

[Back to the evidence](../README.md)

Opening Roobet’s Plinko page loads two records that players do not normally see. We read both on 27 December 2026 while signed out. Times are UTC.

## The game settings list two house edges

The page requests [roobet.com/_api/plinko/config](https://roobet.com/_api/plinko/config). At 01:27 the reply included these two values.

```text
"edge":1,"lightning_edge":4
```

[Full reply](live-settings.json) · [Screenshot](live-settings.jpg)

These settings match the Risk Team’s [99% and 96% figures](correspondence.md) and the 4% in the [published calculator](../math/README.md). We found no screen in the game that shows either value to the player.

The settings show what the live game reported on that day. They do not show when Lightning first used a 4% edge.

## Roobet published version 3 on 13 November

The guide below the game arrives with its own record. [The fields we read](guide-record.json) include these dates.

| Field | Value |
|---|---|
| Created | 12 May 2026, 08:09 |
| Last updated | **13 November 2026, 15:29** |
| Published | 13 November 2026, 15:29 |
| Version | 3 |

The record holds the current demo, invitation and FAQ passages, and the Lightning description. The number 99 does not appear anywhere in its text.

## Comparing the timestamps

On 9 November the player sent Roobet the FAQ image showing “99% RTP”. Four days later the Risk Team [said it was reviewing the player’s points](correspondence.md). These are the two timestamps we can compare for 13 November 2026.

| Event | UTC | Source |
|---|---|---|
| Risk Team email | 14:49:14 | Signed Date header in the original message, recorded in [email checks](email-checks.csv) |
| Publication of guide version 3 | 15:29:38.124 | `publish_time` in the [guide record](guide-record.json) |

The times are 40 minutes and 24 seconds apart, rounded to the nearest second. The record contains version 3 alone. We cannot tell which edit removed the 99% references or whether the correspondence had any bearing on the publication.
