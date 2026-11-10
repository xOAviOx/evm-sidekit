"""Model linear integer unlocks with catch up at the cliff."""


def unlocked(data):
    """Round accrued units down and cap at the total."""
    t, d, c = data["elapsed"], data["duration"], data["cliff"]
    if not (d > 0 and 0 <= c <= d and data["amount"] >= 0):
        raise ValueError("Expected d>0 and 0<=c<=d and data['amount']>=0")
    return 0 if t < c else data["amount"] * min(t, d) // d


def locked(data):
    """Compute remaining unvested units."""
    return data["amount"] - unlocked(data)


def available(data):
    """Subtract already claimed units."""
    n = unlocked(data)
    if not (0 <= data["claimed"] <= n):
        raise ValueError("Expected 0<=data['claimed']<=n")
    return n - data["claimed"]
