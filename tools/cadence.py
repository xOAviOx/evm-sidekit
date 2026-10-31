"""Measure ordered block times in Unix seconds."""

import itertools
import statistics


def intervals(times):
    """Calculate successive time differences."""
    return [b - a for a, b in itertools.pairwise(times)]


def typical(times):
    """Estimate cadence by median interval."""
    return statistics.median(intervals(times))
