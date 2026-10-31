# Measure ordered block times in Unix seconds

[All projects](../README.md) · [Source](../tools/cadence.py) · [Tests](../tests/test_cadence.py)

## `intervals`

Calculate successive time differences.

```sh
python3 run.py cadence intervals '[100,112,136,148]'
```

```json
[12, 24, 12]
```

## `typical`

Estimate cadence by median interval.

```sh
python3 run.py cadence typical '[100,112,136,148]'
```

```json
12
```

## `slowest`

Locate the endpoints of the longest interval.

```sh
python3 run.py cadence slowest '[100,112,136,148]'
```

```json
[112, 136]
```
