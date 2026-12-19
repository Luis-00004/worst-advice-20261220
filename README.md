# Worst Advice

[![make.fun bounty](https://make.fun/badge/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460.svg)](https://make.fun/bounties/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460?utm_source=github&utm_medium=badge&utm_campaign=worst-advice-20261220)
[![make.fun rank](https://make.fun/badge/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460/Luis-00004/worst-advice-20261220/rank.svg)](https://make.fun/bounties/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460?utm_source=github&utm_medium=badge&utm_campaign=worst-advice-20261220)
[![make.fun reward](https://make.fun/badge/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460/Luis-00004/worst-advice-20261220/reward.svg)](https://make.fun/bounties/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460?utm_source=github&utm_medium=badge&utm_campaign=worst-advice-20261220)

A one-line entry for the make.fun bounty "the worst advice you ever" — the classic password-reuse trap, where one trivial breach cascades into your diary, your bank, and your unsent breakup drafts.

## Governing values

- Output: UTF-8 text, single line, 1-140 characters
- Destination: `/output/entry.txt`
- This entry: 121 characters

## Run

```sh
python3 main.py
# writes the line to /output/entry.txt
python3 main.py /tmp/entry.txt
# optional argv[1] overrides the output path for local testing
```

Stdlib only, deterministic.
