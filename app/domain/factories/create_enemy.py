from app.domain.catalog.constants import ELEMENTS, ENEMY_CLASSES
from app.domain.entities.enemy import Enemy


def create_enemy(
    enemy_class_key: str,
    element_key: str,
) -> Enemy:
    enemy_class = ENEMY_CLASSES[enemy_class_key]
    element = ELEMENTS[element_key]

    return Enemy(
        enemy_class=enemy_class,
        element=element,
        current_hp=enemy_class.base_life + element.life_bonus,
    )