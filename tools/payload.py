"""Inspect a hex data field."""

import re


def octets(data):
    """Decode prefixed pairs into byte values."""
    if not (data.startswith("0x") and re.fullmatch("[0-9a-fA-F]*", data[2:])):
        raise ValueError(
            "Expected data.startswith('0x') and re.fullmatch('[0-9a-fA-F]*',data[2:])"
        )
    return list(bytes.fromhex(data[2:]))


def zeros(data):
    """Count zero bytes."""
    return octets(data).count(0)


def size(data):
    """Measure byte length."""
    return len(octets(data))
