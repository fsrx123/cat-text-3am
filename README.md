# The Funniest One-Line Text From Your Cat at 3 A.M.

Entry by @fusu888 for the make.fun bounty
"The Funniest One-Line Text From Your Cat at 3 A.M."

> i knocked your phone off the nightstand so this text would land closer to your face. now feed me

## What it does

`main.py` writes the entry — a single lowercase line, the way a cat would
actually text — to `entry.txt` in the output directory. It validates that
the entry is one line and at most 120 characters, and exits nonzero if
either rule is broken. It writes no other files.

## How to run

```bash
python3 main.py
# or choose the output directory:
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

Without `MAKEFUN_OUTPUT_DIR`, the output goes to `./output/entry.txt`.
The file is UTF-8 with no trailing newline. The entry is 96 characters:
one line, comfortably under the 120-character limit, and `main.py`
refuses to write anything if that ever stops being true.

## The idea

The cat's logic is flawless, at least to the cat: the phone was on the
nightstand, too far from the human's face, so the cat knocked it off —
purely as a delivery optimization, so this text would land closer to
your face. Having done you that favor, the cat immediately collects
payment in the only currency that matters at 3 A.M.: now feed me.
The lowercase, unbothered tone sells it — this is not an apology,
it is a service notification followed by an invoice.

[![make.fun bounty](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60)
[![rank](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60/fsrx123/cat-text-3am/rank.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60)
[![reward](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60/fsrx123/cat-text-3am/reward.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60)
