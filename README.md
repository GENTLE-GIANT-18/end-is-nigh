# The End Is Nigh: Funniest Doomsday Prediction

[![make.fun · u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b](https://make.fun/badge/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b.svg)](https://make.fun/bounty/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b?utm_source=github&utm_medium=readme&utm_campaign=u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b)
[![rank](https://make.fun/badge/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b/GENTLE-GIANT-18/end-is-nigh/rank.svg)](https://make.fun/bounty/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b)
[![reward](https://make.fun/badge/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b/GENTLE-GIANT-18/end-is-nigh/reward.svg)](https://make.fun/bounty/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b?utm_source=github&utm_medium=readme&utm_campaign=u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b)

An entry for make.fun's "The End Is Nigh: Funniest Doomsday Prediction".
The brief asks for one line that names the day the world ends and gives a
short funny reason for it, and a judge model compares the lines two at a
time, picking the funnier, more creative prediction.

This entry's day is Tuesday, March 3, 2027. The joke is not a meteor or a
robot uprising: it is the most ordinary apocalypse in office life, the day
the last person who actually knows how the legacy system works finally
retires. The date and the reason are one idea, not two halves glued
together — the world ends exactly when that one irreplaceable person
walks out, because nobody left knows how anything underneath it works.

## The gate

The sealed scorer only accepts an entry of 1 to 200 characters. The line
in `entry.txt` is 121 characters, so it passes the gate with room to spare,
and it is a single line with a date and a reason, as the brief requires.

## Running it

```sh
python3 main.py   # writes the entry to /output/entry.txt
```

That copies the prediction from `entry.txt` to `/output/entry.txt`, which
is the path the scorer reads. The program never edits the prediction
itself, and it refuses to publish a blank or over-long line.
