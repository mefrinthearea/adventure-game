# Adventure Game

A text-based RPG built in Python as part of my Python fundamentals practice. You pick a class, shop at a tavern, then face three quests where your choices — and your inventory — determine whether you win, lose, or get caught in a lie.

## How to run it

```
python adventure.py
```

(or `python3 adventure.py` depending on your setup)

Just follow the prompts in the terminal.

## What happens in the game

- **Character creation** — choose Mage, Knight, or Assassin (each with a different starting inventory), or fumble the choice and start as a peasant
- **Tavern shopping** — spend your starting gold on food, potions, and ale in a loop that won't let you overspend
- **Quest 1: The Doors of Truth and Lies** — a riddle with a real wrong-answer consequence
- **Quest 2: The Angry Giant** — fight, defend, flee, or try to bluff your way past by offering an item you claim to have (if you don't actually have it, the giant calls your bluff)
- **Quest 3: The Goblin King** — trade an item or your gold for the game's ultimate treasure, or try to steal it and see what happens

Every path — win or lose — reports your final score, gold, and inventory.

## What I practiced building this

- Variables, f-strings, and type conversion (`int()`, `float()`)
- Conditionals (`if`/`elif`/`else`) and nested logic
- `while True` loops with `break` and `continue` (the tavern shop)
- Lists and list methods (`.append()`, `.remove()`, `in`)
- Controlling program flow with `sys.exit()` so a game-over actually ends the game instead of falling through to the next quest

## Known limitations / next steps

- `sys.exit()` is called in eight different spots instead of having one clean exit point — once I learn functions with `return`, I want to refactor this into something more structured
- No replay loop yet — the game runs once and ends; wrapping it in a loop (or adding a "play again?" prompt) is a natural next step
- No save/load — progress doesn't persist between runs
