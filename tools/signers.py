"""Review address lists for threshold approvals without verifying signatures."""


def matched(data):
    """Count distinct approved owners by normalized identifier."""
    return len(
        set(map(str.lower, data["owners"])) & set(map(str.lower, data["approved"]))
    )


def unknown(data):
    """List approvals outside the owner set."""
    return sorted(
        set(map(str.lower, data["approved"])) - set(map(str.lower, data["owners"]))
    )


def needed(data):
    """Count additional distinct owners required."""
    return max(0, data["threshold"] - matched(data))
