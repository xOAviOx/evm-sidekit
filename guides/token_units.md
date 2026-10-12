# Render integer amounts with token decimals

[All projects](../README.md) · [Source](../tools/token_units.py) · [Tests](../tests/test_token_units.py)

## `parts`

Separate whole and fractional base units.

```sh
python3 run.py token_units parts '{"amount":1230000,"decimals":6}'
```

```json
[1, 230000]
```

## `fixed`

Preserve all fractional digits.

```sh
python3 run.py token_units fixed '{"amount":1230000,"decimals":6}'
```

```json
"1.230000"
```

## `compact`

Remove insignificant fractional zeros.

```sh
python3 run.py token_units compact '{"amount":1230000,"decimals":6}'
```

```json
"1.23"
```
