# Your Phone at 3%: A One-Line Comedy Contest

[![make.fun bounty](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b.svg)](https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b)
[![make.fun rank](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b/rank/zalana28/phone-3pct-comedy-entry.svg)](https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b)
[![make.fun reward](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b/reward/zalana28/phone-3pct-comedy-entry.svg)](https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b)

> I have 3% left, so choose wisely: your charger, your dignity, or that 2 a.m. text to your ex.

One sentence, spoken by a phone at 3% battery: 93 characters, under the 140-character limit. The script enforces that limit at runtime and refuses to write an over-length entry.

## Run

```bash
python3 main.py
```

Writes the line to `$OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) and prints it to stdout. To choose the output directory:

```bash
OUTPUT_DIR=/tmp/phone1248 python3 main.py
cat /tmp/phone1248/entry.txt
```

No dependencies — Python 3 standard library only.
