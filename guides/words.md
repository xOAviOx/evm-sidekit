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

## `signed`

Interpret as signed two complement.

```sh
python3 run.py words signed 65535
```

```json
65535
```

## `halves`

Split into high and low 128 bit limbs.

```sh
python3 run.py words halves 258
```

```json
[0, 258]
```

## `flags`

List enabled bit positions from least significant.

```sh
python3 run.py words flags 258
```

```json
[1, 8]
```

## `minimal`

Trim leading zero bytes.

```sh
python3 run.py words minimal 258
```

```json
"0x0102"
```
