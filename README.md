# Sofa Fluff Denial

[![make.fun](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1.svg)](https://make.fun/bounty/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1)
[![rank](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1/Tienne0809/sofa-fluff-r2-entry-dec18/rank.svg)](https://make.fun/bounty/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1)
[![reward](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1/Tienne0809/sofa-fluff-r2-entry-dec18/reward.svg)](https://make.fun/bounty/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1)

![Sofa Fluff Denial](entry.png)

An orange tabby bursts out of a torn sofa cushion in an explosion of
stuffing — fluff on its head, fluff on its chin, one paw raised in a
palm-out "stop" gesture, eyes sliding sideways. It was like this.

## Run

```bash
python3 main.py
```

Renders the 1024x1024 scene procedurally with Pillow (oversampled 2x,
seeded fur strokes, layered stuffing, window light, film grain) and
writes `entry.png` to `/output` when writable. Without Pillow, the
bundled `entry.png` is copied to `/output` instead. All writes are
guarded, so the script is safe on a read-only filesystem.

## License

MIT
