# Evaluate votes where abstentions count for quorum

[All projects](../README.md) · [Source](../tools/ballot.py) · [Tests](../tests/test_ballot.py)

## `cast`

Count participating units.

```sh
python3 run.py ballot cast '{"yes":80,"no":15,"abstain":7,"quorum":100}'
```

```json
102
```

## `quorate`

Check the minimum participation threshold.

```sh
python3 run.py ballot quorate '{"yes":80,"no":15,"abstain":7,"quorum":100}'
```

```json
true
```

## `passes`

Require quorum and strictly more yes than no votes.

```sh
python3 run.py ballot passes '{"yes":80,"no":15,"abstain":7,"quorum":100}'
```

```json
true
```
