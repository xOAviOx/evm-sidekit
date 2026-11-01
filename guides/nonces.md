# Inspect an account nonce sequence

[All projects](../README.md) · [Source](../tools/nonces.py) · [Tests](../tests/test_nonces.py)

## `duplicates`

Find nonces seen multiple times.

```sh
python3 run.py nonces duplicates '[1,2,4,4,5]'
```

```json
[4]
```
