"""Measure ordered block times in Unix seconds."""

import itertools
import statistics


def intervals(times):
    """Calculate successive time differences."""
    return [b - a for a, b in itertools.pairwise(times)]


def typical(times):
    """Estimate cadence by median interval."""
    return statistics.median(intervals(times))


def slowest(times):
    """Locate the endpoints of the longest interval."""
    i = intervals(times).index(max(intervals(times)))
    return times[i : i + 2]
