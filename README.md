# Restart Required: Held Since Tuesday

[![make.fun competition](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![make.fun rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/aam110/makefun-one-liner-20261211-1105/rank.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![make.fun reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/aam110/makefun-one-liner-20261211-1105/reward.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

One honest line from the restart popup that chose its moment: Friday,
4:59 p.m., half-deployed to production, and the one person who can roll
it back already gone. It had been holding the request since Tuesday.

## Run

```sh
python3 main.py
```

Writes the line (193 characters, UTF-8) to `entry.txt` inside
`$MAKEFUN_OUTPUT_DIR` (or `/output` when the variable is unset).
Python standard library only; no network, no subprocesses, deterministic.
