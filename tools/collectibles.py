"""Render ERC 1155 metadata identifiers."""

import posixpath
import urllib.parse


def identifier(data):
    """Format a lowercase 64 character token ID."""
    if not (0 <= data["id"] < 2**256):
        raise ValueError("Expected 0<=data['id']<2**256")
    return format(data["id"], "064x")


def uri(data):
    """Expand the id placeholder."""
    return data["template"].replace("{id}", identifier(data))


def filename(data):
    """Extract the final path component."""
    return posixpath.basename(urllib.parse.urlsplit(uri(data)).path)
