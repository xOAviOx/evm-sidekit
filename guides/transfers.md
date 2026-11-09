# Aggregate decoded transfers for one token

[All projects](../README.md) · [Source](../tools/transfers.py) · [Tests](../tests/test_transfers.py)

## `volume`

Sum raw transferred amounts including repeated movements.

```sh
python3 run.py transfers volume '[["a","b",3],["b","c",1]]'
```

```json
4
```

## `participants`

List unique sender and recipient identifiers.

```sh
python3 run.py transfers participants '[["a","b",3],["b","c",1]]'
```

```json
["a", "b", "c"]
```

## `net`

Calculate net changes by normalized account.

```sh
python3 run.py transfers net '[["a","b",3],["b","c",1]]'
```

```json
{"a": -3, "b": 2, "c": 1}
```
