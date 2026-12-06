# How this entry was checked

Everything below runs on the local machine with Python 3.12 and
Pillow. The entry program itself never touches the network.

## Compile both files

```bash
python3 -m py_compile main.py render.py
```

This has to finish silently, with no errors.

## Render twice, compare hashes

```bash
python3 render.py
sha256sum entry.png
cp entry.png /tmp/first.png
python3 render.py
sha256sum entry.png
cmp /tmp/first.png entry.png
```

The two hashes must be identical and `cmp` must stay quiet.
`render.py` draws from fixed inputs only — no clock, no random
numbers, no downloads — so the same source always yields the same
pixels.

## Copy twice, compare bytes

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out1 python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/out2 python3 main.py
cmp /tmp/out1/entry.png /tmp/out2/entry.png
cmp /tmp/out1/entry.png entry.png
```

Both copies must be byte-identical to each other and to the
repository's `entry.png`. `main.py` additionally rejects any file
that is not a PNG, is not exactly 1024x1024, or is over 1 MiB,
and it re-reads what it wrote to confirm the copy.

## Check the image itself

```bash
python3 -c "from PIL import Image; im = Image.open('entry.png'); print(im.size, im.format)"
ls -l entry.png
```

Expected result: `(1024, 1024) PNG`, far below the 1 MiB cap.

## Look at the page

Open `entry.png` and check by eye: masthead and date clear, ticker
on a single line, lead headline and deck clear of the illustration,
six cards in two rows of three with no text running past its column,
three items in the "Also today" strip, footer legible, nothing
clipped and nothing overlapping.
