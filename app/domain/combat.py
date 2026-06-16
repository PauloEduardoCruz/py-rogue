from dataclasses import dataclass

from app.domain.dice import roll_dice
from app.domain.entities import Character, Enemy

@dataclass(frozen=True)
class AttackResult:
    attack_roll: int
    hit: bool
    damage: int
    target_hp_before: int
    target_hp_after: int


def resolve_attack(attacker: Character, target: Enemy) -> AttackResult:
    target_hp_before = target.current_hp
    attack_roll = roll_dice(6)

    target_defense = target.enemy_class.armor + target.element.defense_bonus
    hit = attack_roll >= target_defense

    if not hit:
        return AttackResult(
            attack_roll=attack_roll,
            hit=False,
            damage=0,
            target_hp_before=target_hp_before,
            target_hp_after=target.current_hp,
        )
    
    raw_damage = (
        attack_roll
        + attacker.character_class.physical_damage
        + attacker.element.damage_bonus
    )

    damage = max(1, raw_damage - target.enemy_class.armor)
    target.current_hp = max(0, target.current_hp - damage)

    return AttackResult(
        attack_roll=attack_roll,
        hit=True,
        damage=damage,
        target_hp_before=target_hp_before,
        target_hp_after=target.current_hp,
    )