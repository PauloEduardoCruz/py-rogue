from app.domain.catalog.characters import MAGE, WARRIOR
from app.domain.catalog.elements import AIR, EARTH, FIRE, WATER
from app.domain.catalog.enemies import GOBLIN, SKELETON


ELEMENTS = {
    "fire": FIRE,
    "water": WATER,
    "earth": EARTH,
    "air": AIR,
}

CHARACTER_CLASSES = {
    "warrior": WARRIOR,
    "mage": MAGE,
}

ENEMY_CLASSES = {
    "goblin": GOBLIN,
    "skeleton": SKELETON,
}