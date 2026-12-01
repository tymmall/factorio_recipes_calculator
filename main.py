from collections import defaultdict
from recipes import RECIPES
from calculator import calculate, machines_needed
import math

print(f"{'Item':<26}{'per second':>8}{'per minute':>9}{'machines':>9}  type")
print("-" * 70)

for name, r in totals.items():
    if name not in RECIPES:
        print(f"{name:<26}{r:>8.2f}{r * 60:>9.0f}{'-':>9}  material")
        continue

    if name.endswith("-plate"):
        machine = "electric-furnace"
    else:
        machine = "assembler-2"

    count = machines_needed(name, r, machine)
    whole = math.ceil(round(count, 6))
    print(f"{name:<26}{r:>8.2f}{r * 60:>9.0f}{whole:>9}  {machine} ({count:.2f})")

totals = defaultdict(float)
calculate(item, rate, totals)

for name, r in totals.items():
    if name not in RECIPES:
        print(f"{name}: {r:.2f}/s (material)")
        continue

    if name.endswith("-plate"):
        machine = "electric-furnace"
    else:
        machine = "assembler-2"

    count = machines_needed(name, r, machine)
    whole = math.ceil(round(count, 6))
    print(f"{name}: {r:.2f}/s, {count:.2f} x {machine}")