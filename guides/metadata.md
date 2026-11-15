# Audit NFT attribute arrays

[All projects](../README.md) · [Source](../tools/metadata.py) · [Tests](../tests/test_metadata.py)

## `incomplete`

Find traits missing a type or value.

```sh
python3 run.py metadata incomplete '{"attributes":[{"trait_type":"Color","value":"Blue"}]}'
```

```json
[]
```
