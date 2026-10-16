"""Convert wei exactly without floating point."""

import decimal


def gwei(wei):
    """Render gwei as a decimal string."""
    return format(decimal.Decimal(str(wei) + "e-9"), "f")


def ether(wei):
    """Render ether as a decimal string."""
    return format(decimal.Decimal(str(wei) + "e-18"), "f")
