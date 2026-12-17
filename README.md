# Midnight Pantry Rescue Recipe Cards

[![make.fun · u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)
[![rank](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/tenma325/midnight-pantry-rescue/rank.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)
[![reward](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/tenma325/midnight-pantry-rescue/reward.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)

Bounty: https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9

**Entry:** Midnight Miso Tuna Butter Rice - a one-person pantry rescue bowl of 200g rice, a 70g tin of tuna, 1 tbsp miso, 10g butter and 1 tsp soy sauce, in an 842-character card with ingredients, a four-step method and one pro tip.

## Built for the cook who is already tired

The card assumes its reader is standing in a kitchen at midnight, possibly in socks, definitely not willing to chop anything. So the method parallelises itself: while the rice heats, the seasoning is stirred in the mug it will not be served in, and every resting step is doing quiet work — melting butter, warming tuna through, letting the miso spread. Nothing in the four steps requires attention at the exact moment it happens, which is the correct design standard for food cooked by the half-asleep.

## The pro tip is structural

Butter placement sounds like garnish advice and is actually architecture. On top of the rice, melted butter pools and greases the surface grains. Under the rice, trapped steam forces it through the whole bowl, carrying the miso with it, so the last spoonful tastes like the first. The card puts this in the pro tip slot because it is the single instruction that most changes the result per word spent.

## The washing-up budget

The recipe dirties three objects: the serving bowl, the mixing mug and the spoon. All three fit one small sink of hot water, and they can be washed during the final rest, so the rescue ends with a fed cook and an empty sink rather than a debt left for the morning.

## How it runs

```bash
python3 main.py
```

The program checks the card against the 600 to 950 character window and the 1000 character cap, confirms the three sections appear in cooking order with every staple named, then writes the card to `/output/entry.txt` and prints the washing-up inventory.

## Files

- `main.py` - the entry program (Python 3, standard library only)
- `README.md` - this file
- `LICENSE` - MIT license

## License

MIT - see `LICENSE` for the full text.

*Butter under the rice, never on top.*
