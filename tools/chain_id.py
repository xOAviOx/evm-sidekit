"""Convert a positive EVM chain identifier."""


def rpc(number):
    """Format an RPC quantity."""
    if not (type(number) is int and number > 0):
        raise ValueError("Expected type(number) is int and number>0")
    return hex(number)


def caip(number):
    """Format an eip155 namespace reference."""
    rpc(number)
    if not (len(str(number)) <= 32):
        raise ValueError("Expected len(str(number))<=32")
    return f"eip155:{number}"


def legacy(number):
    """Compute the two EIP 155 legacy v values."""
    rpc(number)
    return [number * 2 + 35, number * 2 + 36]
