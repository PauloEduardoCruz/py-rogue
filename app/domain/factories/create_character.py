from app.domain.catalog.constants import CHARACTER_CLASSES, ELEMENTS
from app.domain.entities import Character


def create_character(
    name: str,
    character_class_key: str,
    element_key: str,
) -> Character:
    character_class = CHARACTER_CLASSES[character_class_key]
    element = ELEMENTS[element_key]

    return Character(
        name=name,
        character_class=character_class,
        element=element,
        current_hp=character_class.base_life + element.life_bonus,
    )

