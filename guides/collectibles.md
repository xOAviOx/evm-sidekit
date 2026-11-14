# Render ERC 1155 metadata identifiers

[All projects](../README.md) · [Source](../tools/collectibles.py) · [Tests](../tests/test_collectibles.py)

## `identifier`

Format a lowercase 64 character token ID.

```sh
python3 run.py collectibles identifier '{"id":42,"template":"ipfs://sample/{id}.json"}'
```

```json
"000000000000000000000000000000000000000000000000000000000000002a"
```

## `uri`

Expand the id placeholder.

```sh
python3 run.py collectibles uri '{"id":42,"template":"ipfs://sample/{id}.json"}'
```

```json
"ipfs://sample/000000000000000000000000000000000000000000000000000000000000002a.json"
```

## `filename`

Extract the final path component.

```sh
python3 run.py collectibles filename '{"id":42,"template":"ipfs://sample/{id}.json"}'
```

```json
"000000000000000000000000000000000000000000000000000000000000002a.json"
```
