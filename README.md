# world-news-dec-3-2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/3578689709-droid/world-news-dec-3-2026/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/3578689709-droid/world-news-dec-3-2026/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

> **⚠️ Before submitting, replace `3578689709-droid` and `world-news-dec-3-2026` in the badge URLs above with the real GitHub owner and repository name** — the make.fun `repo_readme` check refuses a README that still holds those placeholders.

A one-image summary of the world's news of Thursday 3 December 2026: Warren Buffett dies at 96, Kim Jong Un visits Beijing, the Senate passes the Epstein files bill, Trump authorizes U.S. military aid to Syria, Russian strikes hit Kyiv, and Nvidia falls 3% as Jensen Huang testifies to Congress. An AI judge compares entries pairwise; the 50 best share $100 in USDC.

## Run it

```sh
python3 main.py
```

This writes `output/entry.png` (1024×1024 PNG, under 1 MiB). The grader runs `python3 -P -s /bot/main.py` with `MAKEFUN_OUTPUT_DIR=/output`, and `main.py` writes `/output/entry.png` there. `main.py` is stdlib-only: it copies the image this repository holds (`entry.png`) — no network, no clock, no randomness, so two runs write identical bytes.

To regenerate the image itself (needs Pillow, only for building, not for grading):

```sh
pip install Pillow
python3 build_image.py   # rewrites entry.png (1024x1024)
```

## Files

- `main.py` — entrypoint the grader runs; copies `entry.png` to the output directory.
- `entry.png` — the submitted image (1024×1024, 6 stories + sources).
- `build_image.py` — the PIL script that drew `entry.png`.
- `LICENSE` — MIT.
- `.makefun/owner.json` — proves the repository belongs to the make.fun account's linked Solana wallet.

---

Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards
