# Inspect indexed log topics

[All projects](../README.md) · [Source](../tools/events.py) · [Tests](../tests/test_events.py)

## `counts`

Count first topics for logs with at least one topic.

```sh
python3 run.py events counts '[{"topics":[]},{"topics":["0xff"]}]'
```

```json
{"0xff": 1}
```

## `unindexed`

Locate logs without topics.

```sh
python3 run.py events unindexed '[{"topics":[]},{"topics":["0xff"]}]'
```

```json
[0]
```

## `depths`

Count topics in each event.

```sh
python3 run.py events depths '[{"topics":[]},{"topics":["0xff"]}]'
```

```json
[0, 1]
```
