# BitcoinCapitulationCall

[![make.fun competition](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2.svg)](https://make.fun/c/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![make.fun rank](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/nonicon/BitcoinCapitulationCall/rank.svg)](https://make.fun/c/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![make.fun reward](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/nonicon/BitcoinCapitulationCall/reward.svg)](https://make.fun/c/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)

One definite Bitcoin price call for 00:00 UTC on 8 December 2026,
paired with a single sentence of reasoning.

## The call

The program writes `entry.txt` (278 characters, inside the
1-280 character gate):

> Bitcoin: $45,850 (+6.2% from $43,185) at 00:00 UTC on
> 8 December 2026. After a 27% weekly capitulation that twice
> held $42,000 (4 and 6 Dec) and flushed $4B of forced sales,
> Monday short-covering and dip-buying lift BTC through
> reclaimed $45,000 to the $45,884 resistance shelf.

## Why this number

On 6 December 2026 Bitcoin traded near $43,185, down roughly 27%
in a week after losing $50,000 on 4 December and $45,000 on
5 December. The low near $42,000 was tested twice, on 4 and
6 December, during a record capitulation flush. That double hold
marks seller exhaustion rather than a fresh breakdown, so the
next session's short-covering and dip-buying can reclaim $45,000
and carry price to the $45,884 resistance shelf. The $45,850 call
sits just under that shelf: a bounce sized to the flush that
preceded it, capped where overhead supply is named.

## Running

Standard library only, no network:

```sh
OUTPUT_DIR=/output python3 -P -s main.py
cat /output/entry.txt
```

## License

MIT. See `LICENSE`.
