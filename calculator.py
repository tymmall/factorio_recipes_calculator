from recipes import RECIPES, MACHINES
from collections import defaultdict




def machines_needed(item, rate, machine):
    recipe = RECIPES[item]
    speed = MACHINES[machine]
    result = (rate * recipe["time"]) / (recipe["out"] * speed)
    return result

def calculate(item, rate, totals):
    totals[item] += rate

    if item not in RECIPES:
        return

    recipe = RECIPES[item]
    for ingredient, amount in recipe["in"].items():
        ingredient_rate = rate / recipe["out"] * amount
        calculate(ingredient, ingredient_rate, totals)