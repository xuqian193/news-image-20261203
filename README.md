# news-image-20261203

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/xuqian193/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/xuqian193/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A program that writes one image summing up the world's news of Thursday, 3 December 2026: a day of Russian Shahed drone strikes across Ukraine that killed at least 25 people and damaged Germany's embassy and Kyiv's National Opera, a projectile striking an LNG carrier in the Strait of Hormuz and a Houthi missile aimed at Riyadh shot down as Gulf shipping attacks mount, Kim Jong Un's first state visit to China, Nvidia chief Jensen Huang testifying in public before the US Senate on AI chip export controls, India's upper house voting on raising the Lok Sabha to 850 seats, and the US Senate unanimously passing a second Epstein files bill — plus an ALSO strip (more than 100 feared dead after a migrant boat disaster off Mauritania, the Pentagon confirming China tested a kinetic space weapon in orbit, and the first EU boarding of a suspected Russian "shadow fleet" tanker). Every story was reported on 2–3 December 2026 (sources: Reuters, BBC, CNN, AP); claims by the warring sides are marked as claims, and the Mauritania toll of 224 is marked unconfirmed. Warren Buffett's death (1 December) and Spain's election (29 November) are deliberately not in the picture — they are not 3 December news. `main.py` (Python 3.13, standard library only) copies the bundled `entry.png` (1024×1024, under 1 MiB) to `$MAKEFUN_OUTPUT_DIR/entry.png`; two runs write byte-identical output. `render.py` is the local build script that drew the image with Pillow — every scene is hand-drawn, no scraped pictures.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

---

Entered on [make.fun](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards
