from app.domain.entities.element import Element


FIRE = Element(
    name="Fogo",
    life_bonus=0,
    defense_bonus=0,
    damage_bonus=5,
    critical_chance_bonus=2,
    dice_sides_bonus=3,
)

WATER = Element(
    name="Agua",
    life_bonus=2,
    defense_bonus=2,
    damage_bonus=2,
    critical_chance_bonus=0,
    dice_sides_bonus=4,
)

EARTH = Element(
    name="Terra",
    life_bonus=3,
    defense_bonus=2,
    damage_bonus=0,
    critical_chance_bonus=0,
    dice_sides_bonus=5,
)

AIR = Element(
    name="Ar",
    life_bonus=2,
    defense_bonus=0,
    damage_bonus=0,
    critical_chance_bonus=5,
    dice_sides_bonus=3,
)