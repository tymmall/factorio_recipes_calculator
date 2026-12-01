from collections import defaultdict
from recipes import RECIPES
from calculator import calculate, machines_needed

while True:
    item = input("What do you want to produce? ").strip()
    if item in RECIPES:
        break
    print("I don't know of such an item Available:", ", ".join(RECIPES))

while True:
    try:
        rate = float(input("How much per second? ").replace(",", "."))
        if rate > 0:
            break
        print("Input a number greater than 0.")
    except ValueError:
        print("This is not a number. Try again.")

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
    print(f"{name}: {r:.2f}/s, {count:.2f} x {machine}")