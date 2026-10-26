"""Analyze RPC transaction arrays."""

import collections


def creations(rows):
    """Locate contract creation requests."""
    return [i for i, r in enumerate(rows) if r["to"] is None]


def senders(rows):
    """Count transactions per sender."""
    return dict(collections.Counter(r["from"].lower() for r in rows))


def value(rows):
    """Sum requested native value in wei regardless of outcome."""
    return sum(int(r["value"], 16) for r in rows)
