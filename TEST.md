# TEST.md — how this entry was checked

Environment: Python 3.12.3, Pillow installed for `render.py` only.
`main.py` uses the standard library alone and makes no network calls.

## 1. Render

```bash
python3 render.py
# saved entry.png (1024, 1024)
```

`entry.png` is 1024×1024 PNG, 131,988 bytes (limit 1 MiB),
SHA-256 `b26169c25bf97bf6584629938374172a23b13aa59456176be2c1f621d021814c`.

## 2. Entry program, twice, byte-identical

```bash
MAKEFUN_OUTPUT_DIR=out1 python3 main.py
# wrote out1/entry.png (131988 bytes, sha256 b26169c2...)

MAKEFUN_OUTPUT_DIR=out2 python3 main.py
# wrote out2/entry.png (131988 bytes, sha256 b26169c2...)

cmp out1/entry.png out2/entry.png   # BYTE-IDENTICAL
cmp out1/entry.png entry.png        # MATCHES-REPO
```

## 3. Size / format gates (in `main.py` itself)

- PNG magic bytes checked before copying.
- File over 1 MiB is refused (entry.png is 131,988 bytes).
- Copy is verified byte-for-byte after writing; a mismatch fails.

## 4. Visual check

The rendered page was read as an image: masthead, date, ticker,
lead story with illustration, six cards (2 rows × 3), "Also today"
(3 items), footer — all legible, no clipped or overlapping text.
An earlier draft had the lead deck running into the card row; the
headline and deck were shortened and the page re-rendered and
re-checked before committing.

## 5. Determinism

`render.py` uses no clock, no randomness and no network; the same
source always produces the same `entry.png`. `main.py` only copies
bytes, so two runs are identical.
