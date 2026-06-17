from app.domain.entities.enemy import EnemyClass


GOBLIN = EnemyClass(
    name="Goblin",
    base_life=3,
    base_physical_damage=2,
    base_magic_damage=2,
    base_armor=2,
    base_magic_resistance=1,
    base_critical_chance=0,
    base_dice_sides=2,
)

SKELETON = EnemyClass(
    name="Esqueleto",
    base_life=4,
    base_physical_damage=3,
    base_magic_damage=0,
    base_armor=1,
    base_magic_resistance=1,
    base_critical_chance=1,
    base_dice_sides=2,
)
