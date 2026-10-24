"""Inspect EIP 1559 caps using integer wei per gas."""


def effective(data):
    """Calculate the capped gas price for an eligible transaction."""
    if not (0 <= data["tip"] <= data["cap"] and 0 <= data["base"] <= data["cap"]):
        raise ValueError(
            "Expected 0<=data['tip']<=data['cap'] and 0<=data['base']<=data['cap']"
        )
    return min(data["cap"], data["base"] + data["tip"])


def priority(data):
    """Isolate the effective priority fee per gas."""
    return effective(data) - data["base"]


def total(data):
    """Compute execution fee in wei for supplied gas used."""
    return effective(data) * data["gas"]


def burn(data):
    """Calculate the base fee portion in wei."""
    effective(data)
    return data["base"] * data["gas"]


def reward(data):
    """Calculate the priority portion in wei."""
    return priority(data) * data["gas"]


def headroom(data):
    """Measure unused cap per unit of gas."""
    return data["cap"] - effective(data)
