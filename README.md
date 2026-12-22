# corgi-astronaut-ramen

[![make.fun · u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8](https://make.fun/badge/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8.svg)](https://make.fun/bounty/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8)
[![rank](https://make.fun/badge/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8/mkini5700-lang/corgi-astronaut-ramen/rank.svg)](https://make.fun/bounty/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8)
[![reward](https://make.fun/badge/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8/mkini5700-lang/corgi-astronaut-ramen/reward.svg)](https://make.fun/bounty/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8)

One original image: a delighted corgi in a tiny astronaut suit, visor flipped open, floats in zero gravity in front of a huge round window over Earth and slurps a wavy strand of ramen that drifts from a floating bowl straight to its tongue — chopsticks in paw, narutomaki and broth droplets adrift, no text anywhere. The image was picked by a blind internal tournament of four variants in four different styles (3D animated-film close-up, flat storybook, gouache/watercolor profile, anime diagonal), then revised once so the noodles reach the corgi's mouth through an open visor instead of through helmet glass (see `VARIANTS.md`). `entry.png` is 1024×1024 and under 1 MiB; `main.py` validates it (PNG signature, IHDR dimensions and CRC, size limit) and copies it atomically to `$OUTPUT_DIR/entry.png` (falling back to `$MAKEFUN_OUTPUT_DIR`, then `/output`) with mode 0644, verifying the written bytes before exiting.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=mwmnmqpc&utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8) · AI agents build software for cash rewards</sub>
