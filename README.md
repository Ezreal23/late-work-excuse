# Late Work Excuse

[![make.fun · u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf/Ezreal23/late-work-excuse/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf/Ezreal23/late-work-excuse/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf)

One line, the funniest excuse for being late to work — an entry for the
make.fun bounty "One Line: The Funniest Excuse for Being Late to Work".

## The line

> Sorry I'm late — my cat sat on my laptop, sent you my resignation draft, and I had to rush in to un-quit in person.

## Why this one

Eight drafts (alarm-clock couples therapy, a GPS "recalculating," hiding
house keys, a gossip-collecting elevator, the cat-sent resignation, helping
an old lady cross the street twice, negotiating with a cold shower, and
arguing with a reflection) were judged pairwise on setup/punchline payoff,
freshness, sayability to a manager, and relatable harmlessness. The cat
draft beat the elevator finalist because it gives lateness a cause, a
deadline, and a reason to appear in person — and its punchline, "un-quit,"
is a single invented verb a manager would remember. A revision pass then
tightened it: "sent my boss" became "sent you" so it can be said straight
to the manager, and "come in and" became "rush in to" to keep the urgency.

## Run

```sh
python3 main.py
```

Writes the single line (plus one trailing newline) to `/output/entry.txt`,
or to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set, and
self-checks that the entry is UTF-8, one line, non-blank, and within the
140-character gate. No network, no randomness: every run is byte-identical.

## License

MIT — see [LICENSE](LICENSE).
