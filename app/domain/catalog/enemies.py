from app.domain.entities import EnemyClass


GOBLIN = EnemyClass(
    name="Goblin",
    base_life=3,
    physical_damage=2,
    magic_damage=2,
    armor=2,
    magic_resistance=1,
    critical_chance=0,
)

SKELETON = EnemyClass(
    name="Esqueleto",
    base_life=4,
    physical_damage=3,
    magic_damage=0,
    armor=1,
    magic_resistance=1,
    critical_chance=1,
)