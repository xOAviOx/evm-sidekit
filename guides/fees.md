# Inspect EIP 1559 caps using integer wei per gas

[All projects](../README.md) · [Source](../tools/fees.py) · [Tests](../tests/test_fees.py)

## `effective`

Calculate the capped gas price for an eligible transaction.

```sh
python3 run.py fees effective '{"base":40,"tip":4,"cap":42,"gas":21000}'
```

```json
42
```

## `priority`

Isolate the effective priority fee per gas.

```sh
python3 run.py fees priority '{"base":40,"tip":4,"cap":42,"gas":21000}'
```

```json
2
```

## `total`

Compute execution fee in wei for supplied gas used.

```sh
python3 run.py fees total '{"base":40,"tip":4,"cap":42,"gas":21000}'
```

```json
882000
```

## `burn`

Calculate the base fee portion in wei.

```sh
python3 run.py fees burn '{"base":20,"tip":3,"cap":22,"gas":12000}'
```

```json
240000
```

## `reward`

Calculate the priority portion in wei.

```sh
python3 run.py fees reward '{"base":20,"tip":3,"cap":22,"gas":12000}'
```

```json
24000
```

## `headroom`

Measure unused cap per unit of gas.

```sh
python3 run.py fees headroom '{"base":20,"tip":3,"cap":22,"gas":12000}'
```

```json
0
```
