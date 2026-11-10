# Model linear integer unlocks with catch up at the cliff

[All projects](../README.md) · [Source](../tools/vesting.py) · [Tests](../tests/test_vesting.py)

## `unlocked`

Round accrued units down and cap at the total.

```sh
python3 run.py vesting unlocked '{"amount":1000,"elapsed":7,"cliff":2,"duration":12,"claimed":100}'
```

```json
583
```

## `locked`

Compute remaining unvested units.

```sh
python3 run.py vesting locked '{"amount":1000,"elapsed":7,"cliff":2,"duration":12,"claimed":100}'
```

```json
417
```

## `available`

Subtract already claimed units.

```sh
python3 run.py vesting available '{"amount":1000,"elapsed":7,"cliff":2,"duration":12,"claimed":100}'
```

```json
483
```
