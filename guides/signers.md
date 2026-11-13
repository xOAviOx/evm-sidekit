# Review address lists for threshold approvals without verifying signatures

[All projects](../README.md) · [Source](../tools/signers.py) · [Tests](../tests/test_signers.py)

## `matched`

Count distinct approved owners by normalized identifier.

```sh
python3 run.py signers matched '{"owners":["a","b","c"],"approved":["b","d"],"threshold":2}'
```

```json
1
```

## `unknown`

List approvals outside the owner set.

```sh
python3 run.py signers unknown '{"owners":["a","b","c"],"approved":["b","d"],"threshold":2}'
```

```json
["d"]
```

## `needed`

Count additional distinct owners required.

```sh
python3 run.py signers needed '{"owners":["a","b","c"],"approved":["b","d"],"threshold":2}'
```

```json
1
```
