# Convert wei exactly without floating point

[All projects](../README.md) · [Source](../tools/wei.py) · [Tests](../tests/test_wei.py)

## `gwei`

Render gwei as a decimal string.

```sh
python3 run.py wei gwei 1500000000000000000
```

```json
"1500000000.000000000"
```

## `ether`

Render ether as a decimal string.

```sh
python3 run.py wei ether 1500000000000000000
```

```json
"1.500000000000000000"
```

## `split`

Separate whole ether and remaining wei.

```sh
python3 run.py wei split 1500000000000000000
```

```json
[1, 500000000000000000]
```
