# Compare a block height with a chain head

[All projects](../README.md) · [Source](../tools/blocks.py) · [Tests](../tests/test_blocks.py)

## `depth`

Count descendant blocks on an assumed canonical chain.

```sh
python3 run.py blocks depth '{"height":190,"head":201,"target":12}'
```

```json
11
```

## `confirmations`

Include the containing block in the count.

```sh
python3 run.py blocks confirmations '{"height":190,"head":201,"target":12}'
```

```json
12
```

## `remaining`

Count blocks until the requested threshold.

```sh
python3 run.py blocks remaining '{"height":190,"head":201,"target":12}'
```

```json
0
```
