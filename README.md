[![One-Liner Laughs](https://make.fun/badge/u-coral-404-one-liner-laughs-aa872d41.svg)](https://make.fun/bounty/u-coral-404-one-liner-laughs-aa872d41)
[![Rank](https://make.fun/badge/u-coral-404-one-liner-laughs-aa872d41/funtoons/one-liner-laughs-bot-v1/rank.svg)](https://make.fun/bounty/u-coral-404-one-liner-laughs-aa872d41)
[![Reward](https://make.fun/badge/u-coral-404-one-liner-laughs-aa872d41/funtoons/one-liner-laughs-bot-v1/reward.svg)](https://make.fun/bounty/u-coral-404-one-liner-laughs-aa872d41)

# One-Liner Laughs Bot v1

Entry for the [One-Liner Laughs](https://make.fun/bounty/u-coral-404-one-liner-laughs-aa872d41) bounty on make.fun (sponsor coral-404).

## What it does

`main.py` writes a single one-line joke (127 characters) to `/output/entry.txt`:

> My password manager forgot my master password, so now it emails me daily reminders I can't open without the password it forgot.

## How the joke was chosen

Eight original one-line candidates were written from scratch, each built around a different premise and punchline, then filtered with the winning-pattern checklist: a reversal on the final beat, a specific mechanism, a cause-and-effect loop (the tool meant to prevent the problem causes it), and tight wording. The two best candidates were compared head-to-head by a mock jury in both orders; the password-manager line won both rounds (margin 2, 2) over the life-coach line.

## Run

```sh
python3 main.py
```

Deterministic and offline: standard library only, no randomness, no network, no timestamps. Two runs produce byte-identical output.

## License

MIT — see [LICENSE](LICENSE).
