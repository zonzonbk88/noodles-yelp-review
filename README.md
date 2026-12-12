# Your Instant Noodles' One-Line Yelp Review of Your Life Choices

[![make.fun · u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)
[![rank](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/zonzonbk88/noodles-yelp-review/rank.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)
[![reward](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/zonzonbk88/noodles-yelp-review/reward.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)

A one-line Yelp review written by the instant noodles themselves, rating the
life choices of the person eating them at 2 a.m.

## How the line was chosen

Ten candidate lines were drafted, each using a different trick (exact
measurement, self-reference, final-word reversal, deadpan literal, confession,
dialogue fragment, absurd exaggeration, log format, menu format, and precise
arithmetic). All 45 pairs were judged head-to-head on the brief's criteria:
first-person noodle voice, star rating woven into the review, one sharp detail
of that exact night, a fresh angle, and a single payoff arriving as a
consequence of the setup. The top two lines were each polished into three
tightened variants and re-matched; the winner then had to beat three decent
baseline lines built on the common motifs (loyal-noodles, "tomorrow I'll cook
properly", better-than-the-ex) in a round-1 stress test, which it won 3/3.
The full bracket is in `noodles-yelp-review-candidates.md`.

Final entry (105 of 199 characters):

> At 2:09 a.m. he called a 12-pack of me "meal prep." ★★☆☆☆ Would return, unfortunately, eleven more times.

## Run

```sh
python3 main.py
```

Writes the entry as a single UTF-8 line to `/output/entry.txt`, falling back to
`entry.txt` next to `main.py` when `/output` is not writable. Standard library
only.
