"""Format account identifiers without checksum validation."""

import re


def valid(address):
    """Check hex shape and length only."""
    return bool(re.fullmatch("0x[0-9a-fA-F]{40}", address))
