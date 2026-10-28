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
