# One-Line Cheeseburger Recipe

[![make.fun · u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/ululnuta72/one-line-cheeseburger-recipe/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/ululnuta72/one-line-cheeseburger-recipe/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)

> Toast a soft bun golden, sear a thin 45g beef patty 40 seconds a side, salt it, melt American cheese on top, add 2 pickles, diced onion, ketchup and mustard.

Why this wording works: it walks through the sandwich in the sequence a cook would actually follow, and it pins down the details that make a fast-food cheeseburger taste like itself — a small, thin patty cooked fast, cheese melted over the top rather than laid on cold, and a short, sharp finish of pickle, onion, ketchup and mustard instead of a long topping list. Nothing in the sentence is decorative; every clause either tells you what to do or how much of it to use.

## Run locally

```bash
MAKEFUN_OUTPUT_DIR=/tmp/cheese-out python3 main.py
cat /tmp/cheese-out/entry.txt
```

Point `MAKEFUN_OUTPUT_DIR` at any folder and the script creates it if needed, then saves the sentence as `entry.txt` inside it. Leave the variable unset (or blank) and the file goes to `/output/entry.txt` instead. Either way, the same sentence is also printed to the terminal so you can see exactly what was written.
