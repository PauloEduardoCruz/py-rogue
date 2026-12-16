from app.domain.combat import enemy_attack, player_attack
from app.domain.factories.create_enemy import create_enemy
from app.domain.factories.create_character import create_character


LINE_WIDTH = 72
RESET = "\033[0m"
BOLD = "\033[1m"
DIM = "\033[2m"
GREEN = "\033[32m"
RED = "\033[31m"
YELLOW = "\033[33m"
CYAN = "\033[36m"


def print_header(title: str) -> None:
    print()
    print(f"{BOLD}{'=' * LINE_WIDTH}{RESET}")
    print(f"{BOLD}{title.center(LINE_WIDTH)}{RESET}")
    print(f"{BOLD}{'=' * LINE_WIDTH}{RESET}")


def print_rule() -> None:
    print(f"{DIM}{'-' * LINE_WIDTH}{RESET}")


def hp_bar(current_hp: int, max_hp: int, width: int = 20) -> str:
    current_hp = max(0, current_hp)
    filled = round((current_hp / max_hp) * width)
    empty = width - filled
    color = GREEN if current_hp > max_hp // 2 else YELLOW if current_hp > 0 else RED

    return f"{color}[{'#' * filled}{'.' * empty}]{RESET} {current_hp}/{max_hp}"


def print_combatant(label: str, combatant) -> None:
    print(f"{BOLD}{label}{RESET}: {combatant.title}")
    print(f"  HP              {hp_bar(combatant.current_hp, combatant.max_hp)}")
    print(f"  Dano fisico     {combatant.physical_damage}")
    print(f"  Dano magico     {combatant.magic_damage}")
    print(f"  Armadura        {combatant.armor}")
    print(f"  Res. magica     {combatant.magic_resistance}")
    print(f"  Critico         {combatant.critical_chance}%")
    print(f"  Dado            d{combatant.dice_sides}")


def print_attack(title: str, attacker, target, result) -> None:
    print(f"{CYAN}{BOLD}{title}{RESET}")
    print(f"  Atacante        {attacker.title}")
    print(f"  Alvo            {target.title}")
    print(f"  Tipo            fisico")
    print(f"  Dado            d{attacker.dice_sides} -> {result.roll_dice_result}")
    print(f"  Dano base       {attacker.physical_damage}")
    print(f"  Defesa alvo     {target.armor}")
    print(f"  Dano causado    {RED}{result.damage}{RESET}")
    print(
        "  HP do alvo      "
        f"{result.target_hp_before} -> {result.target_hp_after} "
        f"{hp_bar(result.target_hp_after, target.max_hp, width=12)}"
    )


player = create_character(
    element_key="earth",
    character_class_key="warrior",
)

enemy = create_enemy(
    enemy_class_key="skeleton",
    element_key="earth",
)

print_header("INICIO DO COMBATE")
print_combatant("Jogador", player)
print_rule()
print_combatant("Inimigo", enemy)

print_header("TURNO 1")

player_attack_result = player_attack(player, enemy)
print_attack("Ataque do jogador", player, enemy, player_attack_result)

print_rule()

if enemy.is_alive:
    enemy_attack_result = enemy_attack(enemy, player)
    print_attack("Ataque do inimigo", enemy, player, enemy_attack_result)
else:
    print(f"{YELLOW}Inimigo derrotado antes de contra-atacar.{RESET}")

print_header("FIM DO TURNO")
print_combatant("Jogador", player)
print_rule()
print_combatant("Inimigo", enemy)
