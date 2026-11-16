# Convert a positive EVM chain identifier

[All projects](../README.md) · [Source](../tools/chain_id.py) · [Tests](../tests/test_chain_id.py)

## `rpc`

Format an RPC quantity.

```sh
python3 run.py chain_id rpc 137
```

```json
"0x89"
```

## `caip`

Format an eip155 namespace reference.

```sh
python3 run.py chain_id caip 137
```

```json
"eip155:137"
```

## `legacy`

Compute the two EIP 155 legacy v values.

```sh
python3 run.py chain_id legacy 137
```

```json
[309, 310]
```
