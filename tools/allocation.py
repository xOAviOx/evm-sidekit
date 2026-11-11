"""Divide integer units among weighted recipients."""


def floor(data):
    """Round each proportional share down."""
    w = data["weights"]
    if not (min(w) >= 0 and sum(w) > 0 and data["total"] >= 0):
        raise ValueError("Expected min(w)>=0 and sum(w)>0 and data['total']>=0")
    s = sum(w)
    return [data["total"] * v // s for v in w]
