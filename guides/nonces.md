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

## `gaps`

Locate closed ranges of missing nonces between observations.

```sh
python3 run.py nonces gaps '[1,2,4,4,5]'
```

```json
[[3, 3]]
```

## `first_gap`

Return the first gap or one above the maximum.

```sh
python3 run.py nonces first_gap '[1,2,4,4,5]'
```

```json
3
```
