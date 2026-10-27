"""Compare a block height with a chain head."""


def depth(data):
    """Count descendant blocks on an assumed canonical chain."""
    if not (0 <= data["height"] <= data["head"]):
        raise ValueError("Expected 0<=data['height']<=data['head']")
    return data["head"] - data["height"]


def confirmations(data):
    """Include the containing block in the count."""
    return depth(data) + 1


def remaining(data):
    """Count blocks until the requested threshold."""
    return max(0, data["target"] - confirmations(data))
