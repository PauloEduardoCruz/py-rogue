from dataclasses import dataclass

from app.domain.combat_engine import CombatEngine
from app.domain.factories.create_character import create_character
from app.domain.factories.create_enemy import create_enemy


@dataclass
class GameEngine:
    combat: CombatEngine | None = None

    def start_game(self) -> None:
        player = create_character(
            element_key="earth",
            character_class_key="warrior",
        )

        enemy = create_enemy(
            enemy_class_key="skeleton",
            element_key="earth",
        )

        self.combat = CombatEngine(
            player=player,
            enemy=enemy,
        )

        self.combat.start_player_turn()