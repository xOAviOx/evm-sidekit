"""Inspect unordered JSON RPC batch responses."""


def successes(items):
    """Collect successful ID and result pairs in response order."""
    return [[r["id"], r["result"]] for r in items if "result" in r]
