"""Aggregate decoded transfers for one token."""


def volume(rows):
    """Sum raw transferred amounts including repeated movements."""
    return sum(v for a, b, v in rows)


def participants(rows):
    """List unique sender and recipient identifiers."""
    return sorted({x.lower() for a, b, v in rows for x in (a, b)})


def net(rows):
    """Calculate net changes by normalized account."""
    return {
        x: sum(v * ((b.lower() == x) - (a.lower() == x)) for a, b, v in rows)
        for x in participants(rows)
    }
