from collections import defaultdict
import math

from recipes import RECIPES, BELTS
from calculator import calculate, machines_needed

while True:
    item = input("What do you want to produce? ").strip()
    if item in RECIPES:
        break
    print("Unknown item. Available:", ", ".join(RECIPES))

while True:
    try:
        rate = float(input("How many per second? ").replace(",", "."))
        if rate > 0:
            break
        print("Enter a number greater than 0.")
    except ValueError:
        print("That's not a number, try again.")

totals = defaultdict(float)
calculate(item, rate, totals)

print(f"{'Item':<26}{'per second':>12}{'per minute':>12}{'machines':>10}  type")
print("-" * 80)

for name, r in totals.items():
    if name not in RECIPES:
        print(f"{name:<26}{r:>12.2f}{r * 60:>12.0f}{'-':>10}  material")
        continue

    if name.endswith("-plate"):
        machine = "electric-furnace"
    else:
        machine = "assembler-2"

    count = machines_needed(name, r, machine)
    whole = math.ceil(round(count, 6))
    print(f"{name:<26}{r:>12.2f}{r * 60:>12.0f}{whole:>10}  {machine} ({count:.2f})")

    print()
print("Belts needed (items per second per belt):")
print(f"{'Item':<26}" + "".join(f"{belt:>10}" for belt in BELTS))
print("-" * (26 + 10 * len(BELTS)))

for name, r in totals.items():
    belts = "".join(f"{math.ceil(round(r / cap, 6)):>10}" for cap in BELTS.values())
    print(f"{name:<26}{belts}")