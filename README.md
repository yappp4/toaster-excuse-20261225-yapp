# Toaster Excuse

[![make.fun bounty](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076/yappp4/toaster-excuse-20261225-yapp/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076/yappp4/toaster-excuse-20261225-yapp/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076)

A make.fun entry: one petty toaster, one neglected crumb tray, one burnt
breakfast explained in a single first-person line. The program validates
that the line stays within the 160-character gate before writing it, so a
future edit that breaks the limit fails loudly instead of scoring zero.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/toaster-out python3 main.py
cat /tmp/toaster-out/entry.txt
```

The entrypoint resolves its own location from `__file__`, writes
`entry.txt` into `MAKEFUN_OUTPUT_DIR` (default `/output`), and leaves the
file world-readable for the grader's collector.
