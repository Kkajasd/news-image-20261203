# news-image-20261203

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/Kkajasd/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/Kkajasd/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A one-page newspaper front page summing up the world's news of Thursday,
3 December 2026, under the masthead "The World Today". Lead story: Russian
daytime drone strikes kill 24 across Ukraine, 10 in Kyiv, damaging the
German Embassy near the Opera House, as US Secretary of State Rubio warns
at NATO that the war could "metastasize" beyond Ukraine. Also covered: the
US Senate unanimously passing a second Epstein files bill (House 419-4)
and sending it to President Trump; November 2026 becoming the first month
ever more than 2°C above pre-industrial levels (+2.05°C, Copernicus);
a migrant boat capsizing off Mauritania with 224 of 395 aboard dead;
Gukesh drawing Game 7 of the world chess title against Sindarov; and the
EU boarding the shadow-fleet tanker Soufia 1 in the Arabian Sea. The image
is rendered deterministically with Pillow by `tools/draw_frontpage.py` and
shipped as `entry.png`; `main.ts` (Node 22, stdlib only) validates and
copies it to the output directory. Every story happened, or was first
reported, on 3 December 2026 in some time zone and is sourced in
`SOURCES.md`.

## Run it

```sh
python3 tools/draw_frontpage.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=jxw7zvwb&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>
