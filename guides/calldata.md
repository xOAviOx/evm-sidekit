# Separate a four byte selector from call arguments

[All projects](../README.md) · [Source](../tools/calldata.py) · [Tests](../tests/test_calldata.py)

## `selector`

Read the leading function selector.

```sh
python3 run.py calldata selector '"0x18160ddd"'
```

```json
"0x18160ddd"
```

## `arguments`

Remove the selector.

```sh
python3 run.py calldata arguments '"0x18160ddd"'
```

```json
"0x"
```

## `words`

Split ABI aligned arguments into words.

```sh
python3 run.py calldata words '"0x18160ddd"'
```

```json
[]
```
