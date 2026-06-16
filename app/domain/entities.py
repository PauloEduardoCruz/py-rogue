from dataclasses import dataclass
@dataclass(frozen=True)
class Element:
    name: str
    life_bonus: int
    defense_bonus: int
    damage_bonus: int
    critical_chance_bonus: int
    dice_sides: int


@dataclass(frozen=True)
class CharacterClass:
    name: str
    base_life: int
    physical_damage: int
    magic_damage: int
    armor: int
    magic_resistance: int
    critical_chance: int

@dataclass
class Character:
    name: str
    character_class: CharacterClass
    element: Element
    current_hp: int

    @property
    def title(self) -> str:
        return f"{self.character_class.name} de {self.element.name}"

    @property
    def max_hp(self) -> int:
        return self.character_class.base_life + self.element.life_bonus

    @property
    def damage_bonus(self) -> int:
        return self.element.damage_bonus

    @property
    def is_alive(self) -> bool:
        return self.current_hp > 0


@dataclass(frozen=True)
class EnemyClass:
    name: str
    base_life: int
    physical_damage: int
    magic_damage: int
    armor: int
    magic_resistance: int
    critical_chance: int


@dataclass
class Enemy:
    enemy_class: EnemyClass
    element: Element
    current_hp: int

    @property
    def name(self) -> str:
        return self.enemy_class.name

    @property
    def title(self) -> str:
        return f"{self.enemy_class.name} de {self.element.name}"

    @property
    def max_hp(self) -> int:
        return self.enemy_class.base_life + self.element.life_bonus

    @property
    def damage_bonus(self) -> int:
        return self.element.damage_bonus

    @property
    def is_alive(self) -> bool:
        return self.current_hp > 0
