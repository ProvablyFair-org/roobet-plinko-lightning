"""Read-only checks for the public evidence files. Python 3.9+, no network."""
import argparse
import csv
from datetime import datetime
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction
from hashlib import sha256
from io import StringIO
import json
import math
from pathlib import Path
import re
import runpy
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
CALCULATOR = "6567ebce0facfc507ba3a73293b2406a0e90038b1852e5ec72b1d0d886f4337a"


def require(ok, what):
    if not ok:
        raise SystemExit("Check failed: " + what)


def manifest():
    seen = set()
    for line in (ROOT / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines():
        checksum, name = line.split("  ", 1)
        path = ROOT / name
        require(path.is_file() and ROOT in path.resolve().parents and name not in seen, name)
        require(sha256(path.read_bytes()).hexdigest() == checksum, name + " changed")
        seen.add(name)
    require({"README.md", "verify.py", "evidence/check-guide.py",
             "evidence/live-settings.json", "evidence/guide-record.json",
             "evidence/faq.png", "evidence/faq-updated.png", "evidence/september-post.jpg",
             "evidence/vip-terms.jpg", "evidence/vip-lightning.jpg",
             "evidence/november-promotion.md", "evidence/email-checks.csv",
             "evidence/reply-09-nov.png", "evidence/reply-13-nov.png",
             "evidence/correspondence.md", "evidence/where-we-looked.md",
             "evidence/calculator-edge.jpg", "evidence/live-settings.jpg",
             "evidence/lightning-help.jpg", "evidence/lightning-help-mobile.jpg",
             "math/many-boards.py", "math/many-boards.txt", "compensation.md",
             "evidence/faq.txt", "evidence/lightning.txt", "evidence/indexed-fingerprints.json",
             "evidence/december-pages.csv", "evidence/source-checks.csv",
             "math/reproduce-plinko.py", "math/plinko-results.txt", "math/returns.csv",
             "math/standard-slots.csv", "math/lightning-paths.csv"} <= seen, "manifest")
    print("OK  Matched all %d listed files to SHA256SUMS.txt." % len(seen))


def guide():
    e = ROOT / "evidence"
    g = runpy.run_path(str(e / "check-guide.py"))
    for key in ("faq", "lightning"):
        text = g["normalise"]((e / (key + ".txt")).read_text(encoding="utf-8"))
        require(len(text) == g["INDEX"][key]["length"], key + " length")
        want = "earlier" if key == "faq" else "unchanged"
        require(g["classify"](key, text) == want, key + " transcript")
    with (e / "december-pages.csv").open(encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))
    pages = {r["roobet_url"]: r for r in rows}
    keys = set(g["INDEX"])
    require(len(rows) == len(pages) == 21 and keys == {"free", "play", "faq", "lightning"},
            "December records")
    record = json.loads((e / "guide-record.json").read_text(encoding="utf-8"))
    require(record["url"] == "/casino/game/plinko" and record["page"] in pages
            and record["page"] == "https://roobet.com" + record["url"]
            and record["locale"] == "en-us" and record["_version"] == 3, "guide identity")
    require(record["contains_99"] is False and record["contains_96"] is False,
            "guide record flags")
    # Test the recorded sequence only. These fields do not identify what changed.
    created, updated, published, captured = (
        datetime.strptime(record[field], "%Y-%m-%dT%H:%M:%S.%fZ")
        for field in ("created_at", "updated_at", "publish_time", "captured_utc"))
    require(created <= updated <= published <= captured
            and published.date().isoformat() == "2026-11-13"
            and captured.date().isoformat() == "2026-12-27", "guide record timeline")
    for r in pages.values():
        require(all(r[k] == ("unchanged" if k == "lightning" else "December")
                    for k in keys), "December log")
    entries = set()
    for r in g["LOG"]:
        k, url = r["passage"], r["roobet_url"]
        require(url in pages and k in keys, "known comparison")
        entries.add((url, k))
        require(all(r[s] == pages[url][s] for s in ("captured_utc", "saved_page_sha256")),
                "capture details")
        require(r["indexed_paragraph_sha256"] == g["INDEX"][k]["sha256"]
                and r["december_paragraph_sha256"] == g["DEC"][k]
                and r["matches_index_after_restoring_rate_if_removed"] == "yes", k)
    require(len(entries) == len(g["LOG"]) == 24 and len({u for u, k in entries}) == 6,
            "paired comparisons")
    print("OK  Guide metadata, FAQ and Lightning transcripts, 21 page records and 24 comparisons agree.")


def decimal(value):
    return format(Decimal(value.numerator) / Decimal(value.denominator), "f")


def csv_text(rows):
    output = StringIO()
    csv.writer(output, lineterminator="\n").writerows(rows)
    return output.getvalue()


def models(calculator=None):
    settings = json.loads((ROOT / "evidence/live-settings.json").read_text(encoding="utf-8"))
    standard_edge, lightning_edge = settings["edge"], settings["lightning_edge"]
    require(type(standard_edge) is int and type(lightning_edge) is int
            and (standard_edge, lightning_edge) == (1, 4), "recorded edge settings")
    print("OK  Saved game settings give 1% standard and 4% Lightning.")
    m = runpy.run_path(str(ROOT / "math/reproduce-plinko.py"))
    tables = list(m["tables"]())
    expected = {(mode, n) for mode in ("Low", "Medium", "High") for n in range(8, 17)}
    require(len(tables) == 27 and {(mode, n) for mode, n, _ in tables} == expected
            and all(len(v) == n + 1 for _, n, v in tables)
            and sum(len(v) for _, _, v in tables) == 351, "standard payouts")
    if calculator:
        data = calculator.read_bytes()
        require(sha256(data).hexdigest() == CALCULATOR, "calculator differs from 18 December source")
        js = data.decode("utf-8")
        require(re.search(r"function getLightningPayouts\(\)\s*\{\s*const edge = 4;", js)
                and m["EXAMPLE"] in js, "Lightning settings")
        for mode, n, values in tables:
            block = js.split(mode.lower() + ": {", 1)[1].split("}", 1)[0]
            row = re.search(r"\b%d:\s*\[([^\]]+)\]" % n, block)[1]
            require([Fraction(x.strip()) * 100 for x in row.split(",")] == values,
                    mode + " " + str(n))
        print("OK  Saved calculator source, example hash, 4% edge and 351 standard payout values.")
    summaries = [["mode", "rows", "paths", "rtp_percent", "edge_percent", "expected_loss_per_1000"]]
    slots = [["mode", "rows", "slot_from_zero", "path_count", "gross_multiplier", "gross_sum"]]
    groups = [["slot_from_zero", "peg_factor", "path_count", "slot_multiplier", "gross_sum"]]

    def add(mode, n, gross):
        rtp = gross * 100 / 2**n
        loss = Decimal(decimal(10 * (100 - rtp))).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        summaries.append([mode, n, 2**n, decimal(rtp), decimal(100 - rtp), str(loss)])
        return rtp

    for mode, n, values in tables:
        gross = Fraction()
        for slot, cents in enumerate(values):
            count, payout = math.comb(n, slot), Fraction(cents, 100)
            slots.append([mode, n, slot, count, decimal(payout), decimal(count * payout)])
            gross += count * payout
        result = add(mode, n, gross)
        if mode == "High" and n == 16:
            high = result
    pegs = m["board"](m["EXAMPLE"])
    hits = m["paths"](pegs)
    require(hits == m["check_paths"](pegs) and sum(hits.values()) == 65536, "Lightning paths")
    weights = [sum(factor * count for (s, factor), count in hits.items() if s == slot)
               for slot in range(17)]
    payouts = m["slots"](weights)
    gross = Fraction()
    for (slot, factor), count in sorted(hits.items()):
        amount = payouts[slot] * factor * count
        gross += amount
        groups.append([slot, factor, count, decimal(payouts[slot]), decimal(amount)])
    lightning = add("Lightning example", 16, gross)
    require(high == Fraction("98.9764404296875"), "High 16-row RTP")
    require(lightning == Fraction("95.9764404296875"), "Lightning example 16-row RTP")
    require(high - lightning == lightning_edge - standard_edge, "three-point gap")
    losses = {row[0]: row[-1] for row in summaries[1:] if row[1] == 16}
    require(losses["High"] == "10.24" and losses["Lightning example"] == "40.24", "loss examples")
    return {"returns.csv": csv_text(summaries), "standard-slots.csv": csv_text(slots),
            "lightning-paths.csv": csv_text(groups)}


def outputs():
    script = ROOT / "math/reproduce-plinko.py"
    out = subprocess.check_output([sys.executable, "-I", "-B", str(script)], cwd=script.parent,
                                  text=True, encoding="utf-8")
    require(out == (ROOT / "math/plinko-results.txt").read_text(encoding="utf-8"),
            "plinko-results.txt")
    print("OK  The saved calculator example report reproduces.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--calculator", type=Path, help="Optional local 18 December src/index.js")
    args = parser.parse_args()
    manifest()
    guide()
    for name, result in models(args.calculator).items():
        require(result == (ROOT / "math" / name).read_text(encoding="utf-8"), name)
    print("OK  27 standard tables (351 payouts) and 65,536 Lightning paths. Expected loss per $1,000: $10.24 vs $40.24.")
    outputs()
    print("Scope: public files and arithmetic. Private messages, capture dates and actual bets require separate evidence.")
