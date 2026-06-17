from dataclasses import dataclass

@dataclass(frozen=True)
class Element:
    name: str
    life_bonus: int
    defense_bonus: int
    damage_bonus: int
    critical_chance_bonus: int
    dice_sides_bonus: int
