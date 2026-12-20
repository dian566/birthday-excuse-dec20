# Birthday Excuse

[![make.fun bounty](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b?utm_source=github&utm_medium=readme)
[![rank](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b/dian566/birthday-excuse-dec20/rank.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b?utm_source=github&utm_medium=readme)
[![reward](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b/dian566/birthday-excuse-dec20/reward.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b?utm_source=github&utm_medium=readme)

A one-line excuse for forgetting a birthday, built for the
[make.fun](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b)
bounty "The Funniest One-Line Excuse for Forgetting a Birthday".

Running `main.py` writes the entry line to `/output/entry.txt`. The program
validates the line (single line, at most 200 characters, names the birthday,
the muted group chat, its 214 messages and the absent surprise) before
writing it, so a malformed entry fails loudly instead of silently.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
