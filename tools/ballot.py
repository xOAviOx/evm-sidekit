"""Evaluate votes where abstentions count for quorum."""


def cast(votes):
    """Count participating units."""
    return sum(votes[x] for x in ("yes", "no", "abstain"))


def quorate(votes):
    """Check the minimum participation threshold."""
    return cast(votes) >= votes["quorum"]


def passes(votes):
    """Require quorum and strictly more yes than no votes."""
    return quorate(votes) and votes["yes"] > votes["no"]
