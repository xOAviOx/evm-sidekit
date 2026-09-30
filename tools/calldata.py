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
