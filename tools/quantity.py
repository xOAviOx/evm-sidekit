"""Inspect JSON RPC hex quantities."""

import re


def integer(value):
    """Parse a compact unsigned quantity."""
    if not (re.fullmatch("0x(?:0(?!.)|[1-9a-fA-F][0-9a-fA-F]*)", value)):
        raise ValueError(
            "Expected re.fullmatch('0x(?:0(?!.)|[1-9a-fA-F][0-9a-fA-F]*)',value)"
        )
    return int(value, 16)


def bits(value):
    """Count significant bits."""
    return integer(value).bit_length()


def data(value):
    """Convert quantity to whole byte hex including zero."""
    return "0x" + format(
        integer(value), "0" + str(max(2, ((len(value) - 1) // 2) * 2)) + "x"
    )
