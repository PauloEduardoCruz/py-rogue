from app.domain.combat import resolve_attack
from app.domain.factories.create_enemy import create_enemy
from app.domain.factories.create_character import create_character


player = create_character(
    element_key="fire",
    character_class_key="warrior",
)

enemy = create_enemy(
    enemy_class_key="goblin",
    element_key="fire",
)

print("=== Inicio do combate ===")
print(f"Jogador: {player.title}, HP: {player.current_hp}/{player.max_hp}")
print(f"Inimigo: {enemy.title}, HP: {enemy.current_hp}/{enemy.max_hp}")

result = resolve_attack(player, enemy)

print()
print("=== Ataque ===")
print(f"Dado: {result.roll_dice_result}")
print(f"Quantidade de lados do Dado: {result.dice_sides}")
print(f"Dano causado: {result.damage}")
print(f"HP do inimigo: {result.target_hp_before} -> {result.target_hp_after}")

print()
print("=== Fim do teste ===")
print(f"Inimigo vivo: {enemy.is_alive}")