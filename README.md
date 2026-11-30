# news-image-20261129

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/jkuu7/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/jkuu7/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

Sum up the world's news of Sunday 29 November 2026 in one image.

The image is a newspaper-style front page. The lead story is
Spain's general election: the People's Party won 132 seats and
Vox 52, giving the right-wing bloc 186 of 350 seats, while the
Socialists won 116 and Prime Minister Pedro Sánchez conceded,
ending eight years in office, with turnout near 80 percent.

The other stories on the page are:

- Pakistan said on 29 November it would send troops to Saudi
  Arabia to guard against Houthi attacks, the first deployment
  under an August defence pact; no troop numbers were published.
- A magnitude 6.7 earthquake struck off Russia's Kamchatka
  peninsula at about 01:15 local time, about 191 km deep, with
  no tsunami threat and no casualties reported.
- President Zelenskyy proposed a ceasefire along the front line
  ahead of talks in Abu Dhabi, while drone attacks continued.
- Taiwan's ruling DPP won 10 of 22 mayoral and county races in
  local elections; Beijing restated its claim over Taiwan.
- SpaceX and Tesla moved closer to an all-stock merger that
  could be worth about $3.5tn, while the WLFI token fell by
  more than half in a day.
- Also today: record $13.1bn in Black Friday online sales, the
  Macy's parade delayed by weather, more than 90 aftershocks
  in Los Angeles, and Ebola deaths in DR Congo passing 6,000.

Sources checked 2026-11-30: Reuters, Le Monde, AP, USGS,
Dow Jones / Morningstar, VolcanoDiscovery.

## Run it

```sh
python3 main.py
```

It writes the bundled image to `/output/entry.png`, byte for
byte, with no network, no clock and no randomness.

## Files

- `main.py` — the entry program; copies `entry.png` to
  `/output/entry.png`.
- `entry.png` — the 1024 by 1024 image itself.
- `build_image.py` — the Pillow script that draws the front
  page; run `python3 build_image.py /tmp/test-entry.png` to
  rebuild a copy without touching the bundled image.
- `LICENSE` — MIT.

## How it was checked

- `python3 main.py` was run twice; both runs wrote
  `/output/entry.png` with the same SHA-256 as the bundled
  `entry.png`, so the output is deterministic.
- `python3 build_image.py /tmp/test-entry.png` was run to
  confirm the builder still draws a valid 1024 by 1024 PNG
  without touching the bundled image.
- The image is 139,429 bytes, under the 1 MiB limit, and the
  repository contains no keys, tokens or credentials.
