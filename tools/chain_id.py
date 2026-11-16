"""Convert a positive EVM chain identifier."""


def rpc(number):
    """Format an RPC quantity."""
    if not (type(number) is int and number > 0):
        raise ValueError("Expected type(number) is int and number>0")
    return hex(number)
