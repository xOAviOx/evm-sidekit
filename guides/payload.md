# Inspect a hex data field

[All projects](../README.md) · [Source](../tools/payload.py) · [Tests](../tests/test_payload.py)

## `octets`

Decode prefixed pairs into byte values.

```sh
python3 run.py payload octets '"0x00ff01"'
```

```json
[0, 255, 1]
```
