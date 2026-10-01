"""Encode the body of an ABI string without its offset."""


def length(text):
    """Count UTF8 bytes."""
    return len(text.encode())


def padded(text):
    """Right pad UTF8 data to a multiple of 32 bytes."""
    return text.encode().hex() + "00" * (-length(text) % 32)
