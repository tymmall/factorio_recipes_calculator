# factorio_recipes_calculator

# Factorio Recipes Calculator

A command-line tool that calculates how many machines, belts, and how much raw material you need to produce a Factorio item at a given rate.

## Features

- Walks the full recipe tree down to raw materials (ores).
- Totals each intermediate item, even when it is needed in several places.
- Shows machine counts per step, rounded up to whole machines.
- Shows how many belts of each type (yellow, red, blue, turbo) are needed for each item.

## Requirements

- Python 3.8 or newer
- No external packages

## Usage

```bash
python main.py
```

Then enter an item and a rate per second:

```
What do you want to produce? automation-science-pack
How many per second? 1
```

## Adding recipes

Add an entry to `RECIPES` in `recipes.py`:

```python
"item-name": {"time": 0.5, "out": 1, "in": {"ingredient-name": 2}},
```

## Limitations

- Only a few early-game recipes are included.
- Machine types are fixed: `electric-furnace` for plates, `assembler-2` for everything else.
- Belt counts are per item total, not per lane.
- No modules or beacons yet.

---

**Note:** This is my first project on GitHub, so there may be bugs. Feedback is welcome.