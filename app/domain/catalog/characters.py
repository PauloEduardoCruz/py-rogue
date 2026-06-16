from app.domain.entities import CharacterClass


WARRIOR = CharacterClass(
    name="Guerreiro",
    base_life=5,
    physical_damage=2,
    magic_damage=0,
    armor=2,
    magic_resistance=1,
    critical_chance=0,
)

MAGE = CharacterClass(
    name="Mago",
    base_life=4,
    physical_damage=0,
    magic_damage=3,
    armor=1,
    magic_resistance=2,
    critical_chance=0,
)