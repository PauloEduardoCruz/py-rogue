from __future__ import annotations

from app.domain.game_engine import GameEngine

try:
    from textual.app import App, ComposeResult
    from textual.containers import Container, Horizontal, Vertical
    from textual.widgets import Button, Footer, Header, Static
except ModuleNotFoundError as exc:
    TEXTUAL_IMPORT_ERROR = exc
else:
    TEXTUAL_IMPORT_ERROR = None


def hp_bar(current_hp: int, max_hp: int, width: int = 20) -> str:
    current_hp = max(0, current_hp)
    filled = round((current_hp / max_hp) * width)
    empty = width - filled

    return f"[{'#' * filled}{'.' * empty}] {current_hp}/{max_hp}"


def combatant_text(label: str, combatant) -> str:
    lines = [
        f"{label}: {combatant.title}",
        "",
        f"HP:           {hp_bar(combatant.current_hp, combatant.max_hp)}",
        f"Escudo:       {combatant.shield}",
        f"Dano fisico:  {combatant.physical_damage}",
        f"Dano magico:  {combatant.magic_damage}",
        f"Armadura:     {combatant.armor}",
        f"Res. magica:  {combatant.magic_resistance}",
        f"Critico:      {combatant.critical_chance}%",
        f"Dado:         d{combatant.dice_sides}",
    ]

    if hasattr(combatant, "actions_left"):
        lines.append(f"Acoes:        {combatant.actions_left}/{combatant.actions_per_turn}")

    return "\n".join(lines)


def winner_label(winner: str | None) -> str:
    if winner == "player":
        return "Jogador"

    if winner == "enemy":
        return "Inimigo"

    return "Nenhum"


if TEXTUAL_IMPORT_ERROR is None:

    class PyRogueTextualApp(App):
        CSS = """
        Screen {
            layout: vertical;
        }

        #main {
            height: 1fr;
            padding: 1;
        }

        #combatants {
            height: auto;
        }

        .panel {
            border: solid $accent;
            padding: 1 2;
            margin: 0 1 1 0;
            width: 1fr;
        }

        #status-panel {
            border: solid $warning;
            padding: 1 2;
            margin-bottom: 1;
            height: auto;
        }

        #actions {
            height: auto;
            margin-bottom: 1;
        }

        Button {
            margin-right: 1;
        }

        #log-panel {
            border: solid $success;
            padding: 1 2;
            height: 1fr;
            overflow-y: auto;
        }
        """

        BINDINGS = [
            ("a", "basic_attack", "Ataque"),
            ("s", "shield", "Escudo"),
            ("e", "enemy_turn", "Turno inimigo"),
            ("r", "restart", "Reiniciar"),
            ("q", "quit", "Sair"),
        ]

        def __init__(self) -> None:
            super().__init__()
            self.game = GameEngine()
            self.combat = None
            self.ui_logs: list[str] = []

        def compose(self) -> ComposeResult:
            yield Header(show_clock=True)
            yield Container(
                Horizontal(
                    Static(id="player-panel", classes="panel"),
                    Static(id="enemy-panel", classes="panel"),
                    id="combatants",
                ),
                Static(id="status-panel"),
                Horizontal(
                    Button("Ataque Basico [A]", id="attack", variant="primary"),
                    Button("Escudo [S]", id="shield"),
                    Button("Turno Inimigo [E]", id="enemy-turn", variant="warning"),
                    Button("Reiniciar [R]", id="restart", variant="success"),
                    id="actions",
                ),
                Static(id="log-panel"),
                id="main",
            )
            yield Footer()

        def on_mount(self) -> None:
            self.title = "Py Rogue"
            self.sub_title = "Combate"
            self.start_game()

        def on_button_pressed(self, event: Button.Pressed) -> None:
            if event.button.id == "attack":
                self.action_basic_attack()
            elif event.button.id == "shield":
                self.action_shield()
            elif event.button.id == "enemy-turn":
                self.action_enemy_turn()
            elif event.button.id == "restart":
                self.action_restart()

        def action_basic_attack(self) -> None:
            if self.combat is None:
                return

            self._execute_player_action("Ataque Basico", self.combat.player_basic_attack)

        def action_shield(self) -> None:
            if self.combat is None:
                return

            self._execute_player_action("Escudo", self.combat.player_shield)

        def action_enemy_turn(self) -> None:
            if self.combat is None or self.combat.finished:
                return

            try:
                self.combat.enemy_turn()
            except ValueError as error:
                self.ui_logs.append(str(error))

            self.refresh_screen()

        def action_restart(self) -> None:
            self.start_game()

        def start_game(self) -> None:
            self.game = GameEngine()
            self.game.start_game()
            self.combat = self.game.combat
            self.ui_logs = ["Jogo iniciado."]

            if self.combat is None:
                raise RuntimeError("O jogo nao iniciou um combate.")

            self.refresh_screen()

        def _execute_player_action(self, action_name: str, callback) -> None:
            if self.combat is None or self.combat.finished:
                return

            self.ui_logs.append(f"Acao escolhida: {action_name}.")

            try:
                callback()
            except ValueError as error:
                self.ui_logs.append(str(error))

            self.refresh_screen()

        def refresh_screen(self) -> None:
            if self.combat is None:
                return

            combat = self.combat

            self.query_one("#player-panel", Static).update(
                combatant_text("Jogador", combat.player)
            )
            self.query_one("#enemy-panel", Static).update(
                combatant_text("Inimigo", combat.enemy)
            )
            self.query_one("#status-panel", Static).update(self.status_text())
            self.query_one("#log-panel", Static).update(self.logs_text())

            player_can_act = not combat.finished and combat.player.actions_left > 0
            enemy_can_act = not combat.finished

            self.query_one("#attack", Button).disabled = not player_can_act
            self.query_one("#shield", Button).disabled = not player_can_act
            self.query_one("#enemy-turn", Button).disabled = not enemy_can_act

        def status_text(self) -> str:
            if self.combat is None:
                return "Nenhum combate ativo."

            combat = self.combat

            if combat.finished:
                return (
                    "Combate finalizado.\n"
                    f"Vencedor: {winner_label(combat.winner)}."
                )

            if combat.player.actions_left <= 0:
                next_step = "Acoes acabaram. Execute o turno do inimigo."
            else:
                next_step = "Escolha Ataque Basico, Escudo ou encerre o turno."

            return (
                f"Rodada: {combat.round_number}\n"
                f"Acoes do jogador: {combat.player.actions_left}/"
                f"{combat.player.actions_per_turn}\n"
                f"Proximo passo: {next_step}"
            )

        def logs_text(self) -> str:
            if self.combat is None:
                return ""

            all_logs = [*self.ui_logs, *self.combat.logs]
            return "\n".join(f"- {log}" for log in all_logs[-18:])


def main() -> None:
    if TEXTUAL_IMPORT_ERROR is not None:
        print("Textual nao esta instalado neste ambiente.")
        print("Instale com:")
        print()
        print("    pip install textual")
        print()
        print("Depois rode novamente:")
        print()
        print("    python main2.py")
        return

    PyRogueTextualApp().run()


if __name__ == "__main__":
    main()
