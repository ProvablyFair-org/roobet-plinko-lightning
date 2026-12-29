# What would $1,000 in wagers cost on average?

[Back to the evidence](../README.md)

| 16-row example | Full calculated RTP | Expected loss on $1,000 |
|---|---:|---:|
| High | 98.9764404296875% | $10.24 |
| Lightning | 95.9764404296875% | $40.24 |

Expected loss equals stake multiplied by one minus the return expressed as a fraction. We rounded the dollar figures at the end. **The difference is exactly $30 on these examples.** The [proposed credit](../compensation.md) uses the difference between the nominal rates of 99% and 96%. Outcomes on individual wagers will vary.

## Where the 4% comes from

[Roobet Fairness](https://roobet.com/fair) linked to a Plinko calculator through **Plinko → Verify Results**. The calculator identifier was `plinko-kkqkvy`. Its Lightning calculation selected a 4% house edge. This agrees with the [Risk Team’s reply](../evidence/correspondence.md).

We captured the calculator on 18 December 2026 at 14:37 UTC. The SHA-256 of its extracted `src/index.js` was `6567ebce0facfc507ba3a73293b2406a0e90038b1852e5ec72b1d0d886f4337a`. These line numbers refer to that copy. On 27 December at 01:15 UTC the calculator showed the same source, with the same fingerprint. [Screenshot](../evidence/calculator-edge.jpg)

- Lines 6–10 provide the example game hash and row settings. The calculator opens on Low with eight rows. We evaluated the supplied example hash in Lightning mode with 16 rows.
- Lines 37–87 give the standard paytables. We matched all 351 slot values against those tables.
- Lines 923–927 select the Lightning branch. In lines 878–887, `getLightningPayouts()` sets `const edge = 4;`.
- Lines 227–258 and 721–722 use the High table and scale payouts by 96/99. The generator also accounts for zero slots, bonus pegs, payout caps and rounding.
- Lines 656–659 allow the calculated average to differ from the target by half a percentage point.

The 4% edge is an **input** to the worked example. Reproducing the calculator checks the consequences of that setting. It cannot establish the date of any live deployment or how a historical bet settled.

## Recount the returns

[All 28 results](returns.csv) · [Standard slots](standard-slots.csv) · [Lightning paths grouped by slot and peg factor](lightning-paths.csv)

1. Each row gives a left or right move. Under the published model a board of `n` rows has `2ⁿ` equally likely paths. Slot `j` from the left, starting at zero, receives `C(n,j)` of them.
2. For each of the three standard modes and each row count from 8 through 16, multiply each slot’s gross payout by its path count. Sum and divide by the number of paths. The 27 returns range from 98.90625% to 99.16016%.
3. Lightning also depends on which multiplier pegs the path touches. The [calculation](reproduce-plinko.py) regenerates the example layout and enumerates all 65,536 paths. A second count combines paths with the same column and accumulated bonus at each row. Both counts agree.
4. The [50 groups](lightning-paths.csv) cover every path. For each group, multiply the path count by the peg factor and the slot payout. Sum the `gross_sum` column to get 62,899.12 units of stake. Dividing by 65,536 gives 0.959764404296875. Of these paths, 28,886 pay zero.

The examples cover the base game and exclude separate promotions, rewards or jackpots.

## Does the RTP change when the board changes?

Roobet’s [help box](../evidence/lightning-help.jpg) says the Lightning pegs change position and multipliers every hour. **In the published calculator, the board changes but the return stays at about 96%.** The generator scales each slot’s payout to offset the pegs that lead to it.

We generated 20,000 boards from numbered test hashes using our implementation of the calculator and calculated the theoretical return on each. The lowest RTP was **95.9715%**, the average was **95.9772%** and the highest was **95.9830%**, rounded to four decimal places. The chance of getting at least the stake back ranged from 3.5% to 26.2%.

On every board, 28,886 of the 65,536 paths paid zero. This count excludes paths that returned part of the stake.

[Script](many-boards.py) · [Output](many-boards.txt)

This checks how our implementation behaves under the calculator’s 4% setting. We did not sample 20,000 live boards or wagers. The live game’s [settings](../evidence/live-data.md) list the same 4% edge for Lightning.

## Reproduce locally

From the repository root with Python 3.9 or later, run the first command to check the files and reproduce the example calculations. The second command reruns the 20,000-board calculation and prints the four lines in [the saved output](many-boards.txt). The optional third command compares the inputs to the exact saved calculator source if you have it. It reads that file as text and never executes JavaScript.

```sh
python3 -I verify.py
python3 -I math/many-boards.py
python3 -I verify.py --calculator /path/to/src/index.js
```

The first command checks the published file hashes and reruns the calculator example. It compares the generated report, path groups and payout tables with the saved results. The optional calculator check compares the exact source fingerprint, example hash, Lightning edge and 351 standard payouts. A changed source or different line endings can cause a fingerprint mismatch. The 20,000-board check runs separately.

[Calculator output](plinko-results.txt) · [20,000-board output](many-boards.txt)
