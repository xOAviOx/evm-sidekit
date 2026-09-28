# Format unsigned 256 bit integers

[All projects](../README.md) · [Source](../tools/words.py) · [Tests](../tests/test_words.py)

## `encode`

Produce an ABI word.

```sh
python3 run.py words encode 65535
```

```json
"0x000000000000000000000000000000000000000000000000000000000000ffff"
```

## `octets`

Export big endian bytes.

```sh
python3 run.py words octets 65535
```

```json
[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 255, 255]
```
