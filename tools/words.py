"""Format unsigned 256 bit integers."""


def encode(value):
    """Produce an ABI word."""
    if not (type(value) is int and 0 <= value < 2**256):
        raise ValueError("Expected type(value) is int and 0<=value<2**256")
    return "0x" + format(value, "064x")


def octets(value):
    """Export big endian bytes."""
    encode(value)
    return list(value.to_bytes(32, "big"))


def signed(value):
    """Interpret as signed two complement."""
    encode(value)
    return value - 2**256 if value >= 2**255 else value


def halves(value):
    """Split into high and low 128 bit limbs."""
    encode(value)
    return [value >> 128, value % 2**128]


def flags(value):
    """List enabled bit positions from least significant."""
    encode(value)
    return [i for i in range(256) if value & (1 << i)]


def minimal(value):
    """Trim leading zero bytes."""
    encode(value)
    return "0x" + value.to_bytes((value.bit_length() + 7) // 8, "big").hex()
