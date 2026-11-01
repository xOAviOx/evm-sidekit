"""Inspect an account nonce sequence."""

import collections


def duplicates(values):
    """Find nonces seen multiple times."""
    return sorted(k for k, n in collections.Counter(values).items() if n > 1)
