# Roobet Plinko · 99% on the game page, 96% on Lightning

**[ProvablyFair.org](https://www.provablyfair.org) · Public evidence and calculations · 29 December 2026**

We’ve had seven reports from players about Roobet’s Plinko. One player shared their emails, screenshots and betting history. They asked Roobet a question we still can’t answer.

**Before placing a bet, where could a player see that Lightning had a 96% RTP?**

The FAQ on Roobet’s Plinko game page described a 99% return to player (RTP). The guide listed Low, Medium, High and Lightning together. It explained that Lightning was the most volatile option. We couldn’t find anything in those passages telling players that choosing Lightning also took the house edge from **1% to 4%**.

## What changed on the game page?

| Earlier FAQ | Updated wording checked on 18 December |
|---|---|
| [![Earlier FAQ beginning “In this 99% RTP game”](evidence/faq.png)](evidence/faq.png) | [![Updated FAQ beginning “In this game”](evidence/faq-updated.png)](evidence/faq-updated.png) |

A player [raised the difference publicly in September](evidence/advertised-99.md). We found three references to 99% in earlier indexed copies of Roobet’s guide. By 18 December the figure was gone from the FAQ, the demo instructions and the invitation to bet. We have screenshots of the earlier FAQ. The other two comparisons rely on indexed text.

The guide gave a rate for Plinko as a whole. We found no explicit promise of 99% for Lightning by name. We also found no qualification in the earlier FAQ limiting the 99% to standard mode.

The screenshot on the right matches the text we checked on 18 December. That date refers to the wording check. We don’t know when the screenshot was taken.

[Compare the three passages](evidence/wording.md) · [Mode descriptions](evidence/modes.png) · [Volatility advice](evidence/volatility.png)

## What Roobet told the player

The player who shared their records received this reply from Roobet’s Risk Team on 9 November.

> The advertised 99% RTP relates to Plinko’s standard mode, whereas Lightning mode, the mode you played operates at 96% RTP.

![Roobet’s 9 November reply discussing both the compensation request and a separate bonus](evidence/reply-09-nov.png)

Roobet declined the player’s request for compensation for the RTP difference. In the [same email](evidence/reply-09-nov.png) it offered a **$2,000 bonus with a 10× qualified wagering requirement** for a separate complaint about missed promotional rewards. The offer required acceptance.

The player asked where Roobet had disclosed the 96% before they played. On 13 November the Risk Team said it was reviewing their follow-up. Neither email identified a disclosure.

In a support chat, Roobet later said it had reopened the compensation discussion. The player says the chats took place after the 13 November email and concerned missed rewards only. The two overlapping chat screenshots are undated. [Read the email excerpts and follow-up](evidence/correspondence.md)

As of 29 December, none of the players who contacted us had reported receiving compensation for the RTP difference. This is a summary of what players told us. We don’t have access to Roobet’s payment records.

Roobet’s [guide record](evidence/live-data.md#comparing-the-timestamps) shows a publication on 13 November, about 40 minutes after the email. It doesn’t show what changed. We have no evidence connecting the two events.

## Why did Roobet list Lightning under games with 98% RTP or higher?

Roobet’s [terms for a November VIP promotion](https://roobet.com/promotions/vip-deposit-play-repeat-) name **Lightning Plinko** as an example of a game with **98% RTP or higher**. The Risk Team gave the player **96%** for that same mode.

[![All three wagering contribution rules, including Lightning Plinko in the 98% and above group](evidence/vip-terms.jpg)](evidence/november-promotion.md)

The terms list a 100% contribution for games at 97% RTP or below, 50% above 97%, and 10% for a group at 98% or above. The last two categories overlap. Roobet explicitly names Lightning Plinko in the 10% group. Those percentages describe how much of a wager counts towards the promotion.

The wagering period ended on 8 November. The Risk Team replied on 9 November. We checked the terms after the promotion ended. We haven’t established that this player entered it or what rewards they earned. [Full clause, dates and limits of the comparison](evidence/november-promotion.md)

## Where we checked for the 96%

On 27 and 29 December we checked the [Plinko guide, Lightning help box, Game Policy, Terms, Help Center, Live RTP and Fairness page](evidence/where-we-looked.md). We couldn’t find Lightning’s 96% RTP in any of them.

During the [signed-in check on 29 December](evidence/where-we-looked.md#29-december-2026), we selected Lightning and checked Manual and Auto on both desktop and mobile layouts. Neither the betting screen nor the help box showed 96% RTP or a 4% house edge.

The [game settings sent to the browser](evidence/live-data.md) listed `"edge":1` and `"lightning_edge":4`. The [calculator linked from Roobet’s Fairness page](evidence/calculator-edge.jpg) also used a 4% edge for Lightning.

## What that costs on average

Volatility describes how widely the payouts vary. RTP tells you how much of each dollar wagered the game is expected to return over time.

| Plinko with 16 rows | Calculated RTP | Expected loss per $1,000 wagered |
|---|---:|---:|
| High | 98.97644% | $10.24 |
| Lightning on the example board | 95.97644% | $40.24 |
| Difference | 3 percentage points | **$30.00** |

We checked all 27 standard paytables and counted all 65,536 possible paths on one Lightning board using the example from Roobet’s calculator. The calculator takes 4% as an input. Across [20,000 additional boards we generated](math/many-boards.txt), the average theoretical RTP was 95.9772%.

These figures describe expected returns. The export we reviewed labels bets as Plinko without identifying the mode on each bet. We can’t calculate an individual refund from that export alone. The seven reports are our correspondence count. The detailed records here concern one player.

[Calculation method](math/README.md) · [All 28 results](math/returns.csv) · [Path counts](math/lightning-paths.csv)

## What we’re asking Roobet to do

1. Show where players could see Lightning’s 96% before betting, with dated examples. Explain why the November promotion lists Lightning among games with 98% RTP or higher.
2. Publish when the 99% wording appeared and disappeared, and when Lightning began using a 4% edge.
3. **Return 3% of each Lightning stake** placed at 96% while the player was shown a general 99% rate without clear disclosure of the lower return. Include players who never complained.
4. Publish the dates covered, the number of players credited, the total paid and how anyone missed can claim.

Our [proposed credit](compensation.md) uses the difference between the two rates Roobet quoted. It applies to eligible winning and losing bets. We don’t know the full affected period, what every player saw or why the wording changed.

## Check the evidence

From the repository root, use Python 3.9 or newer. No account, network connection or additional packages are needed.

```sh
python3 -I verify.py
python3 -I math/many-boards.py
```

The first command checks [file hashes](SHA256SUMS.txt), guide records, transcripts, settings, payout tables and the example paths. The second reproduces the 20,000-board check. The public files can’t independently authenticate private emails, date screenshots or establish live settlements. [How we checked the emails](evidence/correspondence.md#how-we-checked-the-messages) · [Check a saved guide](evidence/wording.md#check-a-saved-copy)

The graphics in our X thread use highlights and cropped images. For legibility we rendered the quoted email text at higher resolution from the original messages. Compare the unmarked screenshot excerpts from [9 November](evidence/reply-09-nov.png) and [13 November](evidence/reply-13-nov.png).

## Disclosure and corrections

We contacted Roobet about an audit in November 2025 and received no reply. [Our independence and funding](https://www.provablyfair.org/independence)

If we missed a disclosure, please [send it to us privately](https://www.provablyfair.org/contact). We’ll publish substantive responses and corrections here with dates. Please keep personal messages, account details and betting records out of public issues.
