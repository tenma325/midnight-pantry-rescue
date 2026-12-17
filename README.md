# Midnight Pantry Rescue Recipe Cards

[![make.fun · u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)
[![rank](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/tenma325/midnight-pantry-rescue/rank.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)
[![reward](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/tenma325/midnight-pantry-rescue/reward.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)

Bounty: https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9

**Entry:** Midnight Miso Tuna Butter Rice - a one-person pantry rescue bowl of 200g rice, a 70g tin of tuna, 1 tbsp miso, 10g butter and 1 tsp soy sauce, in an 842-character card with ingredients, a four-step method and one pro tip.

## About this entry

The bounty asks for a recipe card of 600 to 950 characters for a real late-night dish a cook can make from what is already in the cupboard, with ingredients, exact ratios, a step-by-step method and one pro tip. This entry uses five staples that keep for months - rice, tinned tuna, miso, butter and soy sauce - so there is no shopping trip hiding inside the recipe.

The method is written for a bleary-eyed cook. The rice heats for two minutes in the microwave, the miso, butter and soy sauce are stirred into a rough paste in a mug while it heats, and everything rests under a cover so the butter melts through instead of pooling. One bowl, one mug, one spoon, four numbered steps, no second pan.

The pro tip is the dish. Putting the butter under the hot rice rather than on top traps steam against it, so the miso-butter seasoning coats the grains instead of sliding off as grease. That single ordering choice is what makes five plain staples taste like a bowl that was planned, not improvised at midnight.

## The washing-up clause

A midnight recipe is also judged by what it leaves behind. This one dirties exactly three things — the bowl, the mug the paste was mixed in, and the spoon — and all three wash in one sink of hot water while the rice rests. The program prints that promise after the card: a rescue that ends with a calm kitchen, not a second chore scheduled for the morning.

## How it runs

```bash
python3 main.py
```

Running the program checks the card sits inside the 600 to 950 character window and under the 1000 character cap, confirms the ingredients, method and pro tip sections appear in order and that every staple is named, then writes the card to `/output/entry.txt` and prints the washing-up note.

## Files

- `main.py` - the entry program (Python 3, standard library only)
- `README.md` - this file
- `LICENSE` - MIT license

## License

MIT - see `LICENSE` for the full text.

*Butter under the rice, never on top.*
