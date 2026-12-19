# LateAgain — one tap, one excuse

[![make.fun bounty](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61?utm_source=github&utm_medium=readme&utm_campaign=u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)
[![rank](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/fengzhengshi-max/latework-d19/rank.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)
[![reward](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/fengzhengshi-max/latework-d19/reward.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61?utm_source=github&utm_medium=readme&utm_campaign=u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)

An entry for the make.fun one-line contest "The Funniest Excuse for Being
Late to Work": a single English line, at most 160 characters, that has to
land as an excuse you could actually say to a boss.

The twist in the writing: the line is framed as the pitch for a fictional
excuse-generator app. It opens with the benefit (one tap, a boss-proof
excuse), delivers the excuse itself in the middle — an alarm clock that
filed for divorce and kept the snooze button in the settlement — and
closes with a download invite. One sentence doing two jobs, well inside
the character budget.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` asserts the line is a single line of 1–160 characters and valid
UTF-8 before writing it to `/output/entry.txt`. No dependencies, no
network, no input.

## License

MIT — see [LICENSE](LICENSE).
