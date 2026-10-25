# Summarize RPC transaction receipts

[All projects](../README.md) · [Source](../tools/receipts.py) · [Tests](../tests/test_receipts.py)

## `success`

Decode modern execution status.

```sh
python3 run.py receipts success '{"status":"0x0","gasUsed":"0x10","effectiveGasPrice":"0x5","logs":[]}'
```

```json
false
```

## `execution`

Calculate execution charge before any blob fee.

```sh
python3 run.py receipts execution '{"status":"0x0","gasUsed":"0x10","effectiveGasPrice":"0x5","logs":[]}'
```

```json
80
```

## `emitters`

List distinct log emitters in order.

```sh
python3 run.py receipts emitters '{"status":"0x0","gasUsed":"0x10","effectiveGasPrice":"0x5","logs":[]}'
```

```json
[]
```
