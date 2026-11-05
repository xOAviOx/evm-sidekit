"""Inspect indexed log topics."""

import collections


def counts(logs):
    """Count first topics for logs with at least one topic."""
    return dict(
        collections.Counter(r["topics"][0].lower() for r in logs if r["topics"])
    )
