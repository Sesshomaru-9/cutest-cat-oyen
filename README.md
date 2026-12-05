# cutest-cat-oyen

Entry for the make.fun **Cutest Cat Photo Contest**
(`u-mfnakmal-cutest-cat-photo-contest-a8f65d39`).

## The picture

"Oyen" — my orange kitten, sitting in his basket, watching a blue
butterfly, a ball of red yarn at his side. A warm, hand-drawn-by-code
illustration: big amber eyes, pink nose, tabby stripes, and a curled
tail. No photo of a real cat was available, so the kitten is drawn by a
program instead — which the contest allows (photo, drawing or
illustration).

## How it works

- `entry.png` — the finished 1024×1024 illustration (388,966 bytes,
  under the 1 MiB gate). It was rendered once, locally, by
  `render/render_cat.py` (Pillow, kept out of the graded path) and
  committed here.
- `main.py` — Python 3.13 standard library only. It copies `entry.png`
  to `$MAKEFUN_OUTPUT_DIR/entry.png` (falling back to `/output`), after
  a cheap sanity check of the PNG header (magic bytes, dimensions,
  byte cap). It never writes to the repository directory and never
  crashes if the output directory cannot be written.

Run it:

```
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
# wrote /tmp/out/entry.png (388966 bytes)
```

## License

MIT — see `LICENSE`.
