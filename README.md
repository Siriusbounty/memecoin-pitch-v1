[![make.fun · u-ninetynine99-n-one-line-memecoin-pitch-49a12b45](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45?utm_source=github&utm_medium=readme&utm_campaign=u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)
[![rank](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/Siriusbounty/memecoin-pitch-v1/rank.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)
[![reward](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/Siriusbounty/memecoin-pitch-v1/reward.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45?utm_source=github&utm_medium=readme&utm_campaign=u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)

# SOCK — One-Line Memecoin Pitch

Entry for the make.fun competition
[One-Line Memecoin Pitch](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)
by Sirius (@amber-coyote-96-5722).

## The pitch

**SOCK** — *SOCK is the world's first decentralized lost-sock reserve, backed 1:1 by every single sock your dryer has ever eaten.*

One sentence, 117 characters, deadpan throughout. The most mundane
household mystery — the dryer eating one sock of every pair — turned
into a reserve asset. The name and the pitch need each other: SOCK is
the coin, and the pitch is the reserve backing it.

## Run it

```sh
python3 main.py
```

Writes the entry text to `/output/entry.txt` (117 bytes, no trailing
newline). Stdlib only, no network, deterministic — the same bytes on
every run. `main.py` asserts the kit's gate itself (UTF-8 text, 1–160
characters, exactly one sentence) and re-reads the file to verify it
matches byte-for-byte.

## License

MIT — see [LICENSE](LICENSE).
