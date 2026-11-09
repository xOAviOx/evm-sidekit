"""Aggregate decoded transfers for one token."""


def volume(rows):
    """Sum raw transferred amounts including repeated movements."""
    return sum(v for a, b, v in rows)


def participants(rows):
    """List unique sender and recipient identifiers."""
    return sorted({x.lower() for a, b, v in rows for x in (a, b)})
