# Divide integer units among weighted recipients

[All projects](../README.md) · [Source](../tools/allocation.py) · [Tests](../tests/test_allocation.py)

## `floor`

Round each proportional share down.

```sh
python3 run.py allocation floor '{"total":100,"weights":[2,2,3]}'
```

```json
[28, 28, 42]
```

## `dust`

Count undistributed units after rounding.

```sh
python3 run.py allocation dust '{"total":100,"weights":[2,2,3]}'
```

```json
2
```

## `exact`

Assign remainders by size breaking ties by input order.

```sh
python3 run.py allocation exact '{"total":100,"weights":[2,2,3]}'
```

```json
[29, 28, 43]
```
