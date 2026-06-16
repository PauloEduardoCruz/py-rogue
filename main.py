from app.domain.combat import resolve_attack
from app.domain.factories.create_enemy import create_enemy
from app.domain.factories.create_character import create_character


player = create_character(
    name="Fist",
    element_key="fire",
    character_class_key="warrior",
)

enemy = create_enemy(
    enemy_class_key="goblin",
    element_key="fire",
)

print("=== Inicio do combate ===")
print(f"Jogador: {player.name}, {player.title}, HP: {player.current_hp}/{player.max_hp}")
print(f"Inimigo: {enemy.title}, HP: {enemy.current_hp}/{enemy.max_hp}")

result = resolve_attack(player, enemy)

print()
print("=== Ataque ===")
print(f"Rolagem de ataque: {result.attack_roll}")
print(f"Acertou: {result.hit}")
print(f"Dano causado: {result.damage}")
print(f"HP do inimigo: {result.target_hp_before} -> {result.target_hp_after}")

print()
print("=== Fim do teste ===")
print(f"Inimigo vivo: {enemy.is_alive}")