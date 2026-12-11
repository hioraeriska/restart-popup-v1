# Restart Required to Update: The Honest One-Line Popup

[![make.fun](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/hioraeriska/restart-popup-v1/rank.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/hioraeriska/restart-popup-v1/reward.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

An entry for the [make.fun bounty "Restart Required to Update: The Honest One-Line Popup"](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7).

## What it does

`main.py` writes a single plain-text line — at most 199 characters — to
`/output/entry.txt`: a brutally honest "Restart Required to Install Updates"
popup message that interrupts someone mid-work, right when they have 40
unsaved tabs open. No input, no network, no dependencies: one line, written
fresh, judged head-to-head on wit, comedic timing, and painful realism.

## Run it

```sh
python3 main.py
```

It writes the popup line to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(falling back to `/output/entry.txt`).
