"""Compare the recorded passages with saved pages or individual paragraphs, offline."""
import argparse
import csv
from hashlib import sha256
from html.parser import HTMLParser
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
INDEX = json.loads((HERE / "indexed-fingerprints.json").read_text(encoding="utf-8"))
with (HERE / "source-checks.csv").open(encoding="utf-8", newline="") as f:
    LOG = list(csv.DictReader(f))
DEC = {row["passage"]: row["december_paragraph_sha256"] for row in LOG}
START = {"free": "At Roobet Plinko, you can try",
         "play": "Are you ready to try Roobet Plinko",
         "faq": "In this ", "lightning": "Lightning: In the lightning mode"}
EDIT = {"free": "try the game first", "play": "Place your bet in this game",
        "faq": "In this game"}
RATE = "99% RTP "


def digest(text):
    return sha256(text.encode("utf-8")).hexdigest()


def normalise(text):
    return " ".join(text.split()).replace("Lightning :", "Lightning:")


class Visible(HTMLParser):
    def __init__(self):
        super().__init__()
        self.text = []
        self.depth = 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "noscript", "svg"):
            self.depth += 1

    def handle_endtag(self, tag):
        if tag in ("script", "style", "noscript", "svg") and self.depth:
            self.depth -= 1

    def handle_data(self, data):
        if not self.depth:
            self.text.append(data)


def classify(key, paragraph):
    old = digest(paragraph) == INDEX[key]["sha256"]
    new = digest(paragraph) == DEC[key]
    if key == "lightning":
        return "unchanged" if old and new else "unknown"
    later = EDIT[key]
    earlier = later.replace("game", RATE + "game")
    if old and earlier in paragraph and digest(paragraph.replace(earlier, later, 1)) == DEC[key]:
        return "earlier"
    if new and later in paragraph and digest(paragraph.replace(later, earlier, 1)) == INDEX[key]["sha256"]:
        return "December"
    return "unknown"


def read_page(data):
    parser = Visible()
    parser.feed(data.decode("utf-8-sig"))
    parser.close()
    text = normalise(" ".join(parser.text))
    for key, prefix in START.items():
        results = set()
        pos = text.find(prefix)
        while pos >= 0:
            for size in {INDEX[key]["length"], INDEX[key]["length"] - len(RATE)}:
                result = classify(key, text[pos:pos+size])
                if result != "unknown":
                    results.add(result)
            pos = text.find(prefix, pos + 1)
        yield key, ", ".join(sorted(results)) or "unknown"


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("files", type=Path, nargs="+", help="Saved HTML or UTF-8 text")
    cli.add_argument("--paragraph", choices=START, help="Compare the entire text of one paragraph")
    args = cli.parse_args()
    for file in args.files:
        if args.paragraph:
            print(file.name, classify(args.paragraph, normalise(file.read_text(encoding="utf-8-sig"))))
        else:
            print(file.name, dict(read_page(file.read_bytes())))
