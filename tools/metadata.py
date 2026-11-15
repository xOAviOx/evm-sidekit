"""Audit NFT attribute arrays."""


def incomplete(item):
    """Find traits missing a type or value."""
    return [
        i
        for i, r in enumerate(item["attributes"])
        if not r.get("trait_type") or "value" not in r
    ]


def names(item):
    """List known trait types in first seen order."""
    return list(
        dict.fromkeys(
            r["trait_type"] for r in item["attributes"] if r.get("trait_type")
        )
    )
