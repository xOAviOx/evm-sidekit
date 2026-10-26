# Analyze RPC transaction arrays

[All projects](../README.md) · [Source](../tools/transactions.py) · [Tests](../tests/test_transactions.py)

## `creations`

Locate contract creation requests.

```sh
python3 run.py transactions creations '[{"from":"0xaa","to":"0xbb","value":"0x10"}]'
```

```json
[]
```
