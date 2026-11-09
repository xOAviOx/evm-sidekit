"""Aggregate decoded transfers for one token."""


def volume(rows):
    """Sum raw transferred amounts including repeated movements."""
    return sum(v for a, b, v in rows)
