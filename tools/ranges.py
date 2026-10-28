"""Break an inclusive block interval into RPC batches."""


def batches(data):
    """Partition without overlaps or gaps."""
    a, b, n = data["start"], data["end"], data["size"]
    if not (0 <= a <= b and n > 0):
        raise ValueError("Expected 0<=a<=b and n>0")
    return [[i, min(i + n - 1, b)] for i in range(a, b + 1, n)]
