"""Does the RTP change when the Lightning board changes? Python 3.9+, no network.
Builds boards from numbered test hashes with the generator in reproduce-plinko.py,
then works out each board's exact return. Usage: python3 -I math/many-boards.py [boards]
"""
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import runpy
import sys

model = runpy.run_path(str(Path(__file__).resolve().parent / "reproduce-plinko.py"))
count = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
returns, zero_paths, stake_back = [], set(), []
for i in range(count):
    pegs = model["board"](sha256(b"pf-roobet-board-%d" % i).hexdigest())
    hits = model["check_paths"](pegs)
    weights = [0] * 17
    for (slot, factor), paths in hits.items():
        weights[slot] += factor * paths
    payouts = model["slots"](weights)
    returns.append(sum(Fraction(p) * w for p, w in zip(payouts, weights)) * 100 / 65536)
    zero_paths.add(sum(n for (slot, _), n in hits.items() if not payouts[slot]))
    stake_back.append(sum(n for (slot, f), n in hits.items() if payouts[slot] * f >= 1) * 100 / 65536)
print("Boards:", count)
print("RTP percent, lowest %.4f, average %.4f, highest %.4f"
      % (min(returns), sum(returns) / count, max(returns)))
print("Zero-payout paths out of 65,536:", ", ".join(map(str, sorted(zero_paths))))
print("Chance of getting at least the stake back, percent: %.1f to %.1f" % (min(stake_back), max(stake_back)))
