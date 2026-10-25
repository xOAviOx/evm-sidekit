"""Summarize RPC transaction receipts."""


def success(receipt):
    """Decode modern execution status."""
    return {"0x0": False, "0x1": True}[receipt["status"]]
