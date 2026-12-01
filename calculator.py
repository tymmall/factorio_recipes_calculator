from recipes import RECIPES, MACHINES





def machines_needed(item, rate, machine):
    recipe = RECIPES[item]
    speed = MACHINES[machine]
    result = (rate * recipe["time"]) / (recipe["out"] * speed)
    return result