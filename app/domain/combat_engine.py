from dataclasses import dataclass, field

from app.domain.combat import enemy_attack, player_attack, player_gain_shield
from app.domain.entities.character import Character
from app.domain.entities.enemy import Enemy


@dataclass
class CombatEngine:
    player: Character
    enemy: Enemy
    round_number: int = 1
    logs: list[str] = field(default_factory=list)
    finished: bool = False
    winner: str | None = None

    def start_player_turn(self) -> None:
        self.player.actions_left = self.player.actions_per_turn
        self.logs.append(f"Rodada {self.round_number}: turno do jogador.")


    def player_basic_attack(self) -> None:
        self._ensure_player_can_act()

        result = player_attack(self.player, self.enemy)
        self.player.actions_left -= 1

        self.logs.append(
            f"Jogador atacou {self.enemy.title}: "
            f"dado {result.roll_dice_result}, "
            f"dano {result.damage}, "
            f"HP do alvo {result.target_hp_before} -> {result.target_hp_after}."
        )

        self._check_finished()


    def player_shield(self) -> None:
        self._ensure_player_can_act()

        shield_before = self.player.shield
        result = player_gain_shield(self.player)
        self.player.actions_left -= 1

        self.logs.append(
            f"Jogador ganhou {result} de escudo "
            f"({shield_before} -> {self.player.shield})."
        )


    def enemy_turn(self) -> None:
        if self.finished:
            raise ValueError("Combate ja terminou.")
        
        result = enemy_attack(self.enemy, self.player)

        self.logs.append(
            f"{self.enemy.title} atacou: "
            f"dado {result.roll_dice_result}, "
            f"dano {result.damage}, "
            f"HP do alvo {result.target_hp_before} -> {result.target_hp_after}."
        )

        self._check_finished()

        if not self.finished:
            self.round_number += 1
            self.start_player_turn()


    def _ensure_player_can_act(self) -> None:
        if self.finished:
            raise ValueError("Combate ja terminou.")
        
        if not self.player.is_alive:
            raise ValueError("Personagem morto nao pode agir.")
        
        if self.player.actions_left <= 0:
            raise ValueError("Jogador nao tem acoes restantes.")
        

    def _check_finished(self) -> None:
        if not self.enemy.is_alive:
            self.finished = True
            self.winner = "player"

        elif not self.player.is_alive:
            self.finished = True
            self.winner = "enemy"
        
