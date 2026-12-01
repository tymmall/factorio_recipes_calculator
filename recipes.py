RECIPES = {
    "iron-gear-wheel": {
        "time": 0.5,
        "out": 1,
        "in": {"iron-plate": 2},
    },
    "iron-plate": {
        "time": 3.2,
        "out": 1,
        "in": {"iron-ore": 1},
    },
    "copper-plate": {
        "time": 3.2,
        "out": 1,
        "in": {"copper-ore": 1},
    },
    "copper-cable": {
        "time": 0.5,
        "out": 2,
        "in": {"copper-plate": 1},
    },
    "electronic-circuit": {
        "time": 0.5,
        "out": 1,
        "in": {"iron-plate": 1, "copper-cable": 3},
    },
    "automation-science-pack": {
        "time": 5,
        "out": 1,
        "in": {"copper-plate": 1, "iron-gear-wheel": 1},
    },
}

MACHINES = {
    "assembler-1": 0.5,
    "assembler-2": 0.75,
    "assembler-3": 1.25,
    "electric-furnace": 2,
}


BELTS = {
    "yellow": 15,
    "red": 30,
    "blue": 45,
    "turbo": 60
}