"""Render integer amounts with token decimals."""


def parts(data):
    """Separate whole and fractional base units."""
    d = data["decimals"]
    if not (0 <= d <= 255 and data["amount"] >= 0):
        raise ValueError("Expected 0<=d<=255 and data['amount']>=0")
    return list(divmod(data["amount"], 10**d))


def fixed(data):
    """Preserve all fractional digits."""
    a, b = parts(data)
    return str(a) + ("." + str(b).zfill(data["decimals"]) if data["decimals"] else "")


def compact(data):
    """Remove insignificant fractional zeros."""
    s = fixed(data)
    return s.rstrip("0").rstrip(".") if "." in s else s
