"""Inspect indexed log topics."""

import collections


def counts(logs):
    """Count first topics for logs with at least one topic."""
    return dict(
        collections.Counter(r["topics"][0].lower() for r in logs if r["topics"])
    )


def unindexed(logs):
    """Locate logs without topics."""
    return [i for i, r in enumerate(logs) if not r["topics"]]


def depths(logs):
    """Count topics in each event."""
    return [len(r["topics"]) for r in logs]
