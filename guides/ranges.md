# Break an inclusive block interval into RPC batches

[All projects](../README.md) · [Source](../tools/ranges.py) · [Tests](../tests/test_ranges.py)

## `batches`

Partition without overlaps or gaps.

```sh
python3 run.py ranges batches '{"start":500,"end":512,"size":5}'
```

```json
[[500, 504], [505, 509], [510, 512]]
```

## `filters`

Build hexadecimal log filter bounds.

```sh
python3 run.py ranges filters '{"start":500,"end":512,"size":5}'
```

```json
[{"fromBlock": "0x1f4", "toBlock": "0x1f8"}, {"fromBlock": "0x1f9", "toBlock": "0x1fd"}, {"fromBlock": "0x1fe", "toBlock": "0x200"}]
```

## `sizes`

Report blocks per batch.

```sh
python3 run.py ranges sizes '{"start":500,"end":512,"size":5}'
```

```json
[5, 5, 3]
```
