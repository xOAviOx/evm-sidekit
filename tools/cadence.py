"""Measure ordered block times in Unix seconds."""

import itertools


def intervals(times):
    """Calculate successive time differences."""
    return [b - a for a, b in itertools.pairwise(times)]
