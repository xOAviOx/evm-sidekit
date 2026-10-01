# Encode the body of an ABI string without its offset

[All projects](../README.md) · [Source](../tools/abi_text.py) · [Tests](../tests/test_abi_text.py)

## `length`

Count UTF8 bytes.

```sh
python3 run.py abi_text length '"é"'
```

```json
2
```

## `padded`

Right pad UTF8 data to a multiple of 32 bytes.

```sh
python3 run.py abi_text padded '"é"'
```

```json
"c3a9000000000000000000000000000000000000000000000000000000000000"
```

## `body`

Combine the length word and padded bytes.

```sh
python3 run.py abi_text body '"é"'
```

```json
"0x0000000000000000000000000000000000000000000000000000000000000002c3a9000000000000000000000000000000000000000000000000000000000000"
```
