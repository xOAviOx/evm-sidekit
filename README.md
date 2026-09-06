# EVM Sidekit

Read EVM data, convert units and inspect example transactions offline. No RPC or wallet required.

## Try it

Use Python 3.11 or newer. No dependencies, network access or setup required.
Run `python3 run.py` to browse projects, then `python3 run.py PROJECT` for commands.
Pass one JSON value as the last argument or pipe JSON into standard input.
Each guide includes runnable examples. Array indices start at zero unless indicated.

```sh
python3 run.py quantity integer '"0x5208"'
```

Run all tests with `python3 -m unittest discover -s tests`.
These utilities are for small, well-formed inputs. Check the guides for units and conventions.

Amounts in base units are integers. Estimates use the inputs you provide and omit unlisted fees. No transactions are signed or sent.

## Example library

Run `python3 examples.py` to browse projects and `python3 examples.py PROJECT`
to list named inputs and compatible commands. For example, try the following
from the repository root.

```sh
python3 examples.py quantity zero
python3 examples.py quantity zero --input-only | python3 run.py quantity integer
```

The [JSON fixtures](examples/) contain sample inputs and recorded outputs.
The test suite replays these snapshots to catch changes in behavior. They
supplement the independently specified unit tests.

## Offline chain directory

Look up a network by its decimal chain ID, hexadecimal RPC quantity or
keywords. Numeric lookups are exact. Text searches match all query terms.

```sh
python3 reference.py 137
python3 reference.py 0x89
python3 reference.py arbitrum --limit 5
```

The directory uses a snapshot of 2,986 entries from
[ethereum-lists/chains](https://github.com/ethereum-lists/chains)
via [chainid.network](https://chainid.network/chains.json), retrieved on
December 17, 2026. See the [MIT license](CHAINS-LICENSE).
Each populated block of 100 IDs has a record. Only identification and
currency fields are stored. An unspecified status means the source omitted
it. Names and symbols can repeat and the snapshot includes inactive networks.


The reference is an automated batch import. Each data commit adds one
indexed record to the JSON Lines collection. Author dates were deliberately
spread across earlier calendar dates for the profile graph. These dates
do not represent separate work sessions. The committer timestamps record
the actual import date.

### Reverse lookup by coin type

Run `python3 reference.py --coin 60` to list networks reporting SLIP-44
coin type 60 in the bundled snapshot. The argument is a decimal coin type.
Multiple networks can share a type. Networks without an explicit
`slip44` field are excluded. Use the ordinary lookup for a chain ID.

## History

This collection was generated with Codex on December 17, 2026. Earlier Git author
dates are retrospective calendar assignments. The committer timestamps reflect
when the commits were created.

## Projects

| Project | Purpose |
| --- | --- |
| [quantity](guides/quantity.md) | Inspect JSON RPC hex quantities |
| [payload](guides/payload.md) | Inspect a hex data field |
| [addresses](guides/addresses.md) | Format account identifiers without checksum validation |
| [words](guides/words.md) | Format unsigned 256 bit integers |
| [calldata](guides/calldata.md) | Separate a four byte selector from call arguments |
| [abi_text](guides/abi_text.md) | Encode the body of an ABI string without its offset |
| [token_units](guides/token_units.md) | Render integer amounts with token decimals |
| [wei](guides/wei.md) | Convert wei exactly without floating point |
| [fees](guides/fees.md) | Inspect EIP 1559 caps using integer wei per gas |
| [receipts](guides/receipts.md) | Summarize RPC transaction receipts |
| [transactions](guides/transactions.md) | Analyze RPC transaction arrays |
| [blocks](guides/blocks.md) | Compare a block height with a chain head |
| [ranges](guides/ranges.md) | Break an inclusive block interval into RPC batches |
| [cadence](guides/cadence.md) | Measure ordered block times in Unix seconds |
| [nonces](guides/nonces.md) | Inspect an account nonce sequence |
| [events](guides/events.md) | Inspect indexed log topics |
| [transfers](guides/transfers.md) | Aggregate decoded transfers for one token |
| [vesting](guides/vesting.md) | Model linear integer unlocks with catch up at the cliff |
| [allocation](guides/allocation.md) | Divide integer units among weighted recipients |
| [ballot](guides/ballot.md) | Evaluate votes where abstentions count for quorum |
| [signers](guides/signers.md) | Review address lists for threshold approvals without verifying signatures |
| [collectibles](guides/collectibles.md) | Render ERC 1155 metadata identifiers |
| [metadata](guides/metadata.md) | Audit NFT attribute arrays |
| [chain_id](guides/chain_id.md) | Convert a positive EVM chain identifier |
| [rpc_batch](guides/rpc_batch.md) | Inspect unordered JSON RPC batch responses |
