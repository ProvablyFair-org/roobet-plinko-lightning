# Where could a player see Lightning’s 96% RTP?

[Back to the evidence](../README.md)

## 27 December 2026

We reviewed the public pages while signed out and placed no bets. Times are UTC. A signed-in copy of the Plinko guide saved the same day matched the [December wording](wording.md).

| Where | What it said | Lightning’s RTP shown? |
|---|---|---|
| [Lightning help box, desktop](lightning-help.jpg) · 01:05 | Describes large payouts, multiplier pegs and how often the board changes | No |
| [Lightning help box, mobile layout](lightning-help-mobile.jpg) · 01:06 | Same text as desktop | No |
| [Game Policy](https://roobet.com/game-policy), clauses 4.40 to 4.44 · [screenshot](game-policy.jpg) · 01:07 | Lists four Plinko modes. Clause 4.41 says Lightning adds multipliers and skull fields that reduce the multiplier to zero | No |
| [Plinko guide](https://roobet.com/casino/game/plinko) | Describes all four modes and still calls Plinko a high RTP game | No |
| [Live RTP](https://roobet.com/live-rtp) | Ranks games by recent payouts. Plinko was not listed | No |
| [Live game settings](live-data.md) · [screenshot](live-settings.jpg) · 01:27 | The page loads a settings file listing `"edge":1` and `"lightning_edge":4` | Only as a setting in the page data |
| [Terms of Service](https://roobet.com/terms-and-conditions) | No mention of Plinko, Lightning or RTP | No |
| [Help Center, House Games](https://help.roobet.com/en/articles/10261516-roobet-house-games) | Explains that the mode changes the multipliers. Searches for “RTP” and “lightning” returned no articles | No |
| [Fairness page](https://roobet.com/fair), Plinko tab · [screenshot](fairness-plinko.jpg) · 01:14 | Explains the seeds and says the board changes periodically. Does not mention Lightning or a return. Links to a calculator | No |
| [Calculator](../math/README.md) linked from that tab · [screenshot](calculator-edge.jpg) · 01:15 | The source code sets `edge` to 4 for Lightning. Running it prints a bet’s multiplier | Only as a setting in the code |

We found no percentage for Lightning in the game interface text we inspected. We searched the page’s main script, `DkMx8lf9.js`, SHA-256 `7aee0342e651577c6dc1a7873d57d9a5183b3594bb7e11a6a385121b45aa478f`.

The calculator’s source matched the [18 December copy](../math/README.md#where-the-4-comes-from). The Lightning payout function sets its edge on line 879.

The Plinko explanation on the Fairness page gave no separate percentage for Lightning.

The two help box screenshots were taken while signed out. The board behind the box shows no multiplier pegs and a timer at zero, so its slot values should not be used to calculate a return.

## 29 December 2026

We opened the [English Plinko game page](https://roobet.com/casino/game/plinko) and confirmed in the account menu that we were signed in. We checked one account in a desktop browser, using its normal layout and a 390 × 844 mobile viewport. We placed no bets.

| What we checked | What we saw |
|---|---|
| Switching from High to Lightning | No notice of a change in RTP or house edge appeared. |
| Manual and Auto with Lightning selected in both layouts | Neither betting panel showed 96% RTP or a 4% house edge for Lightning. |
| Lightning help box in both layouts | The text described multiplier pegs and hourly changes. It gave no RTP or house edge. |
| Plinko guide and [Roobet Originals guide](https://roobet.com/casino/category/roobet-games?sort=pop_desc) | We found descriptions of Lightning without a separate RTP. The Plinko FAQ still read “In this game…” |
| Game Policy, Terms, Help Center, Fairness page and Live RTP | We found no Lightning rate. The 4% in Game Policy clause 4.57 relates to Coinflip. Live RTP lists recent returns. Plinko was absent from the three time periods we checked. |

These are our observations from the signed-in check. The [desktop](lightning-help.jpg) and [mobile layout](lightning-help-mobile.jpg) screenshots above document the signed-out check on 27 December. We have not included screenshots of the signed-in account.

## Scope of the checks

The main URL and 19 regional versions in our [December records](december-pages.csv) share an English guide. The short address is another route to the same guide. We do not count these routes as independent evidence.

These checks cover the pages, dates and layouts described above. We cannot establish what other accounts saw, what appeared on earlier versions or what Roobet may have sent to individual players.

We also checked [a November VIP promotion](november-promotion.md) on 28 December. That page named Lightning Plinko in a category for games at 98% RTP or higher. It did not give players the 96% figure in the Risk Team’s reply.
