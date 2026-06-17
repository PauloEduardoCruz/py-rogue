from dataclasses import dataclass

from app.domain.dice import roll_dice
from app.domain.entities.character import Character
from app.domain.entities.enemy import Enemy

@dataclass(frozen=True)
class AttackResult:
    roll_dice_result: int
    dice_sides: int
    damage: int
    target_hp_before: int
    target_hp_after: int


def resolve_attack(attacker: Character, target: Enemy) -> AttackResult:
    target_hp_before = target.current_hp
    target_defense = target.armor

    attacker_dice_sides = attacker.dice_sides
    attacker_physical_damage = attacker.physical_damage

    roll_dice_result = roll_dice(attacker_dice_sides)
    
    raw_damage = (roll_dice_result + attacker_physical_damage)
    damage = max(1, raw_damage - target_defense)
    target.current_hp = max(0, target.current_hp - damage)

    return AttackResult(
        roll_dice_result=roll_dice_result,
        dice_sides=attacker_dice_sides,
        damage=damage,
        target_hp_before=target_hp_before,
        target_hp_after=target.current_hp,
    )
