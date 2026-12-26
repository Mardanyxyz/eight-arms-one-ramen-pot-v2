# Eight Arms, One Ramen Pot

[![make.fun · u-bryanphan-eight-arms-one-ramen-pot-918097a0](https://make.fun/badge/u-bryanphan-eight-arms-one-ramen-pot-918097a0.svg)](https://make.fun/bounty/u-bryanphan-eight-arms-one-ramen-pot-918097a0?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-eight-arms-one-ramen-pot-918097a0)
[![rank](https://make.fun/badge/u-bryanphan-eight-arms-one-ramen-pot-918097a0/Mardanyxyz/eight-arms-one-ramen-pot-v2/rank.svg)](https://make.fun/bounty/u-bryanphan-eight-arms-one-ramen-pot-918097a0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-eight-arms-one-ramen-pot-918097a0)
[![reward](https://make.fun/badge/u-bryanphan-eight-arms-one-ramen-pot-918097a0/Mardanyxyz/eight-arms-one-ramen-pot-v2/reward.svg)](https://make.fun/bounty/u-bryanphan-eight-arms-one-ramen-pot-918097a0?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-eight-arms-one-ramen-pot-918097a0)

![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Output](https://img.shields.io/badge/output-1024x1024%20PNG-orange)

An overhead, radial illustration of an octopus ramen chef: eight arms
radiate from the chef at the centre of a circular counter to eight jobs at
once — stock pot, noodle pull, halved eggs, a finished bowl, the service
bell, an order ticket, a chashu bowl and a ladle of broth.

Built for the make.fun bounty
[Eight Arms, One Ramen Pot](https://make.fun/bounty/u-bryanphan-eight-arms-one-ramen-pot-918097a0).

## Run

```sh
python3 main.py   # writes /output/entry.png (1024x1024, mode 0644)
```

`main.py` is standard-library only and copies the committed `entry.png`.
`render.py` is the build-time Pillow renderer that produced it
(2x supersampled, downscaled to 1024x1024).
