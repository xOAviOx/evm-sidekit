"""Summarize RPC transaction receipts."""


def success(receipt):
    """Decode modern execution status."""
    return {"0x0": False, "0x1": True}[receipt["status"]]


def execution(receipt):
    """Calculate execution charge before any blob fee."""
    return int(receipt["gasUsed"], 16) * int(receipt["effectiveGasPrice"], 16)


def emitters(receipt):
    """List distinct log emitters in order."""
    return list(dict.fromkeys(log["address"].lower() for log in receipt["logs"]))
