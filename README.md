# The Funniest Gym Excuse

[![make.fun](https://make.fun/badge/u-ronigrv-the-funniest-gym-excuse-59c7324c.svg)](https://make.fun/bounty/u-ronigrv-the-funniest-gym-excuse-59c7324c)
[![rank](https://make.fun/badge/u-ronigrv-the-funniest-gym-excuse-59c7324c/cunong05/u-ronigrv-the-funniest-gym-excuse-59c7324c/rank.svg)](https://make.fun/bounty/u-ronigrv-the-funniest-gym-excuse-59c7324c)
[![reward](https://make.fun/badge/u-ronigrv-the-funniest-gym-excuse-59c7324c/cunong05/u-ronigrv-the-funniest-gym-excuse-59c7324c/reward.svg)](https://make.fun/bounty/u-ronigrv-the-funniest-gym-excuse-59c7324c)

Entry for the [make.fun bounty "The Funniest Gym Excuse"](https://make.fun/bounty/u-ronigrv-the-funniest-gym-excuse-59c7324c): one line, the funniest excuse for skipping the gym today.

## The entry

> I can't go to the gym today — my motivation filed for remote work and my trainers are still in the box, unopened, judging me.

## How it works

`main.py` writes that single line to `/output/entry.txt` (or `$OUTPUT_PATH` when set, for local testing). Before writing it validates the entry against the competition gate: 1–200 characters, a single line, not whitespace-only, no trailing newline — and it re-reads and re-validates what was actually written.

Run locally:

```sh
OUTPUT_PATH=/tmp/entry.txt python3 main.py
cat /tmp/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
