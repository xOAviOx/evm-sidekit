"""Format account identifiers without checksum validation."""

import re


def valid(address):
    """Check hex shape and length only."""
    return bool(re.fullmatch("0x[0-9a-fA-F]{40}", address))


def short(address):
    """Abbreviate for a display label."""
    if not (valid(address)):
        raise ValueError("Expected valid(address)")
    return address[:6] + "…" + address[-4:]


def zero(address):
    """Detect the all zero address."""
    if not (valid(address)):
        raise ValueError("Expected valid(address)")
    return int(address, 16) == 0
