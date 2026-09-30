"""Separate a four byte selector from call arguments."""

import re


def selector(data):
    """Read the leading function selector."""
    if not (re.fullmatch("0x[0-9a-fA-F]{8}(?:[0-9a-fA-F]{2})*", data)):
        raise ValueError(
            "Expected re.fullmatch('0x[0-9a-fA-F]{8}(?:[0-9a-fA-F]{2})*',data)"
        )
    return data[:10].lower()


def arguments(data):
    """Remove the selector."""
    selector(data)
    return "0x" + data[10:]


def words(data):
    """Split ABI aligned arguments into words."""
    s = arguments(data)[2:]
    if not (len(s) % 64 == 0):
        raise ValueError("Expected len(s)%64==0")
    return ["0x" + s[i : i + 64] for i in range(0, len(s), 64)]
