# The World in One Day — 28 November 2026 (v3)

[![make.fun](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128)
![rank](https://make.fun/badge/news-image-20261128/basecil/news-image-20261128-v3/rank.svg)
![reward](https://make.fun/badge/news-image-20261128/basecil/news-image-20261128-v3/reward.svg)

A newspaper front page summing up Saturday 28 November 2026's world news
in one image: 32 stories across 9 regions — 12 illustrated in a 4×3 grid,
each numbered to match its dot on the world map, plus 20 more in an
"ALSO TODAY" index.

V3 keeps the v1 front page the judge liked best (v1: 98.7410%, rank 53) and
fixes v1's 9 date-wrong stories with v2's verified dates (v2: 97.5354%,
rank 1539, dense newspaper layout the judge liked less). Every story here
happened or was first reported on Saturday 28 November 2026.

https://make.fun/bounty/news-image-20261128

## The day

- **Kunar school blast** — 10 killed, 110 hurt in Afghanistan
- **Drone war record** — Russia claims 1,246 drones downed in one night
- **Missile over Riyadh** — Saudi defences down a Houthi missile
- **Taiwan votes** — KMT takes 11 of 22, Taipei mayor re-elected with 53.7%
- **Victoria flips** — Labor loses after 12 years in Australia
- **Macy's 100th parade** — a day late at last, in New York
- **Palmeiras lift fourth Libertadores** — 1–0 over Estudiantes in Montevideo
- **Black Friday: $13.1bn** — record US online sales, Adobe says
- **Ebola vaccine trial** — Uganda starts Africa's first mRNA Ebola trial
- **El Niño floods** — Piura under waist-high water after 12 hours of rain
- **Brentford stun United** — 4–0 at Old Trafford
- **Malinin wins in Tokyo** — NHK Trophy, 305.31 pts

## How it runs

`main.py` (Python 3, standard library only, no network) copies the
bundled `entry.png` (1024×1024, under 1 MiB) to
`$MAKEFUN_OUTPUT_DIR/entry.png`. A byte-for-byte copy is fully
deterministic: every run writes identical bytes.

The image was composed ahead of time with PIL (`compose.py` in the
parent directory of the build workspace): flat editorial illustrations,
typeset headlines, a schematic world map, and the index. All facts were
verified against reporting published on 28 November 2026. Every headline,
summary and index item was measured to fit in at most two lines — nothing
is silently truncated.

## License

MIT — see LICENSE.
