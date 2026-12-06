# The World in One Day — Saturday 5 December 2026

[![make.fun bounty](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/jajanb923-netizen/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/jajanb923-netizen/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

One newspaper front page carrying the world news of Saturday
5 December 2026, entered in make.fun's
[news-image-20261205](https://make.fun/bounty/news-image-20261205)
competition.

## On the page

The masthead names the day. The lead story is the attack on the
Reko Diq mine in Pakistan — five dead, some thirty people taken
hostage, and about 950 rescued. Around it: a tanker burning in
the Strait of Hormuz and a US F-16 down with its pilot safe; at
least four dead in Kyiv; twenty-six dead in Fujian. A lower band
carries Gambia, the US jobs picture, El Niño and Gaza, and the
ticker along the foot adds the markets, the Papua death toll
reaching 62, Saudi Arabia and Tunisia.

Each headline was checked against reporting published on
5 December 2026 (CNN, Reuters, AP among them) before it was
drawn. Nothing on the page is invented, and no headline claims
more than the day's reporting supported.

## How it runs

The 1024×1024 PNG is drawn with Pillow by `work/draw.py`, kept
beside this repository. What ships here is the finished
`entry.png` plus `main.py`: standard library only, no network.
It copies the image to `/output/entry.png` after checking the
gate's shape rules — PNG magic, the 1 MiB and 1024-pixel caps,
every chunk's CRC, the IEND trailer — and confirms the written
copy hashes exactly like the source. Two runs write identical
bytes.

Try it locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
