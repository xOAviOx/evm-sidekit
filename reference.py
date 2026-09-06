"""Search the bundled offline reference. All output is JSON."""

import argparse
import json
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "reference"


def records():
    for part in sorted(SOURCE.glob("*.jsonl")):
        with part.open(encoding="utf-8") as stream:
            for line in stream:
                yield from json.loads(line)["entries"]


def find(query):
    """Use exact identifiers first, then match all terms by substring."""
    query = query.strip()
    if not query:
        raise ValueError("Supply a search term")
    if query.lower().startswith("0x") or query.isdecimal():
        target = int(query, 16 if query.lower().startswith("0x") else 10)
        yield from (r for r in records() if r["id"] == target)
        return
    terms = query.casefold().split()
    for row in records():
        fields = [str(v).casefold() for v in row.values()]
        if all(any(term in field for field in fields) for term in terms):
            yield row


def related(query):
    """Find networks with this explicit SLIP-44 coin type."""
    code = int(query, 10)
    if code < 0:
        raise ValueError("Expected a nonnegative coin type")
    with (SOURCE.parent / "coin-types.jsonl").open(encoding="utf-8") as stream:
        for line in stream:
            row = json.loads(line)
            if row["code"] == code:
                ids = set(row["members"])
                yield from (r for r in records() if r["id"] in ids)
                return


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", nargs="+", help="chain ID, name or symbol")
    parser.add_argument(
        "--limit", type=int, default=10, help="Maximum results (default 10)"
    )
    parser.add_argument(
        "--coin",
        action="store_true",
        help="Find networks with this explicit SLIP-44 coin type",
    )
    args = parser.parse_args()
    if args.limit < 1:
        parser.error("Expected a positive limit")
    try:
        lookup = related if args.coin else find
        result = list(lookup(" ".join(args.query)))
    except ValueError as error:
        parser.error(str(error))
    print(
        json.dumps(
            {"total": len(result), "results": result[: args.limit]},
            ensure_ascii=False,
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
