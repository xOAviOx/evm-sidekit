"""Inspect unordered JSON RPC batch responses."""

import collections


def successes(items):
    """Collect successful ID and result pairs in response order."""
    return [[r["id"], r["result"]] for r in items if "result" in r]


def failures(items):
    """Collect error codes alongside request IDs."""
    return [[r["id"], r["error"]["code"]] for r in items if "error" in r]


def duplicate_ids(items):
    """Find ambiguous response identifiers."""
    return [x for x, n in collections.Counter(r["id"] for r in items).items() if n > 1]
