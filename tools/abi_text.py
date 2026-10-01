"""Encode the body of an ABI string without its offset."""


def length(text):
    """Count UTF8 bytes."""
    return len(text.encode())
