# Inspect unordered JSON RPC batch responses

[All projects](../README.md) · [Source](../tools/rpc_batch.py) · [Tests](../tests/test_rpc_batch.py)

## `successes`

Collect successful ID and result pairs in response order.

```sh
python3 run.py rpc_batch successes '[{"id":7,"result":"0x10"}]'
```

```json
[[7, "0x10"]]
```

## `failures`

Collect error codes alongside request IDs.

```sh
python3 run.py rpc_batch failures '[{"id":7,"result":"0x10"}]'
```

```json
[]
```

## `duplicate_ids`

Find ambiguous response identifiers.

```sh
python3 run.py rpc_batch duplicate_ids '[{"id":7,"result":"0x10"}]'
```

```json
[]
```
