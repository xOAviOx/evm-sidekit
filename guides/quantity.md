# Inspect JSON RPC hex quantities

[All projects](../README.md) · [Source](../tools/quantity.py) · [Tests](../tests/test_quantity.py)

## `integer`

Parse a compact unsigned quantity.

```sh
python3 run.py quantity integer '"0x5208"'
```

```json
21000
```

## `bits`

Count significant bits.

```sh
python3 run.py quantity bits '"0x5208"'
```

```json
15
```

## `data`

Convert quantity to whole byte hex including zero.

```sh
python3 run.py quantity data '"0x5208"'
```

```json
"0x5208"
```
