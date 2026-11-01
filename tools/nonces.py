"""Inspect an account nonce sequence."""

import collections
import itertools


def duplicates(values):
    """Find nonces seen multiple times."""
    return sorted(k for k, n in collections.Counter(values).items() if n > 1)


def gaps(values):
    """Locate closed ranges of missing nonces between observations."""
    return [
        [a + 1, b - 1] for a, b in itertools.pairwise(sorted(set(values))) if b > a + 1
    ]


def first_gap(values):
    """Return the first gap or one above the maximum."""
    g = gaps(values)
    return g[0][0] if g else max(values) + 1
