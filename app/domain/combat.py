from dataclasses import dataclass
from typing import Union

from app.domain.dice import roll_dice
from app.domain.entities.character import Character
from app.domain.entities.enemy import Enemy

CombatTarget = Union[Character, Enemy]

@dataclass(frozen=True)
class AttackResult:
    roll_dice_result: int
    damage: int
    target_hp_before: int
    target_hp_after: int


def player_attack(attacker: Character, target: Enemy) -> AttackResult:
    return _resolve_attack(
        attacker_damage=attacker.physical_damage,
        attacker_dice_sides=attacker.dice_sides,
        target_defense=target.armor,
        target=target,
    )


def enemy_attack(attacker: Enemy, target: Character) -> AttackResult:
    return _resolve_attack(
        attacker_damage=attacker.physical_damage,
        attacker_dice_sides=attacker.dice_sides,
        target_defense=target.armor,
        target=target,
    )


def _resolve_attack(
    attacker_damage: int,
    attacker_dice_sides: int,
    target_defense: int,
    target: CombatTarget,
) -> AttackResult:
    target_hp_before = target.current_hp

    roll_dice_result = roll_dice(attacker_dice_sides)
    raw_damage = roll_dice_result + attacker_damage
    damage = max(1, raw_damage - target_defense)
    target.current_hp = max(0, target.current_hp - damage)

    return AttackResult(
        roll_dice_result=roll_dice_result,
        damage=damage,
        target_hp_before=target_hp_before,
        target_hp_after=target.current_hp,
    )


def player_gain_shield(player: Character) -> int:
    player.shield += 2

    return 2
