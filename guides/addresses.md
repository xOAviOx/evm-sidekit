# Format account identifiers without checksum validation

[All projects](../README.md) · [Source](../tools/addresses.py) · [Tests](../tests/test_addresses.py)

## `valid`

Check hex shape and length only.

```sh
python3 run.py addresses valid '"0x1111111111111111111111111111111111111111"'
```

```json
true
```

## `short`

Abbreviate for a display label.

```sh
python3 run.py addresses short '"0x1111111111111111111111111111111111111111"'
```

```json
"0x1111…1111"
```

## `zero`

Detect the all zero address.

```sh
python3 run.py addresses zero '"0x1111111111111111111111111111111111111111"'
```

```json
false
```
