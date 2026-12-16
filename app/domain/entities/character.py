from dataclasses import dataclass
from app.domain.entities.element import Element

@dataclass(frozen=True)
class CharacterClass:
    name: str
    base_life: int
    base_physical_damage: int
    base_magic_damage: int
    base_armor: int
    base_magic_resistance: int
    base_critical_chance: int
    base_dice_sides: int

@dataclass
class Character:
    character_class: CharacterClass
    element: Element
    current_hp: int
    shield: int = 0
    actions_per_turn: int = 2
    actions_left: int = 0

    @property
    def title(self) -> str:
        return f"{self.character_class.name} de {self.element.name}"

    @property
    def max_hp(self) -> int:
        return self.character_class.base_life + self.element.life_bonus
    
    @property
    def armor(self) -> int:
        return self.character_class.base_armor + self.element.defense_bonus
    
    @property
    def magic_resistance(self) -> int:
        return self.character_class.base_magic_resistance + self.element.defense_bonus
    
    @property
    def physical_damage(self) -> int:
        return self.character_class.base_physical_damage + self.element.damage_bonus
    
    @property
    def magic_damage(self) -> int:
        return self.character_class.base_magic_damage + self.element.damage_bonus
    
    @property
    def critical_chance(self) -> int:
        return self.character_class.base_critical_chance + self.element.critical_chance_bonus
    
    @property
    def dice_sides(self) -> int:
        return self.character_class.base_dice_sides + self.element.dice_sides_bonus

    @property
    def is_alive(self) -> bool:
        return self.current_hp > 0
