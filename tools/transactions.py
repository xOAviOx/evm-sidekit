"""Analyze RPC transaction arrays."""


def creations(rows):
    """Locate contract creation requests."""
    return [i for i, r in enumerate(rows) if r["to"] is None]
