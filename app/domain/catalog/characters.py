from app.domain.entities.character import CharacterClass


WARRIOR = CharacterClass(
    name="Guerreiro",
    base_life=5,
    base_physical_damage=2,
    base_magic_damage=0,
    base_armor=2,
    base_magic_resistance=1,
    base_critical_chance=0,
    base_dice_sides=2,
)

MAGE = CharacterClass(
    name="Mago",
    base_life=4,
    base_physical_damage=0,
    base_magic_damage=3,
    base_armor=1,
    base_magic_resistance=2,
    base_critical_chance=0,
    base_dice_sides=2,
)
