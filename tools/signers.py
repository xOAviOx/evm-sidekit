"""Review address lists for threshold approvals without verifying signatures."""


def matched(data):
    """Count distinct approved owners by normalized identifier."""
    return len(
        set(map(str.lower, data["owners"])) & set(map(str.lower, data["approved"]))
    )
