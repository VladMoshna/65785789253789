from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich.table import Table
import random

console = Console()

history = []

def show_menu():
    console.clear()
    panel = Panel("[1] Почати гру\n[2] Історія ігор\n[3] Вихід", style="bold cyan", title="КНП")
    console.print(panel)


def get_result(player, pc):
    if player == pc:
        return "Нічия"
    elif ((player == "Камінь" and pc == "Ножиці") or (player == "Ножиці" and pc == "Папір") or (player == "Папір" and pc == "Камінь")):
        return "Перемога"
    else:
        return "Поразка"
    
def color_result(result):
    if result == "Перемога":
        return "[green]Перемога[/green]"
    elif result == "Поразка":
        return "[red]Поразка[/red]"
    else:
        return "[yellow]Нічия[/yellow]"

def game_play():
    choice_map = {
        "1": "Камінь",
        "2": "Ножиці",
        "3": "Папір"
    }

    player_choice_key = Prompt.ask("Оберіть: [1] Камінь, [2] Ножиці, [3] Бумага", choices=["1", "2", "3"])
    player_choice = choice_map[player_choice_key]
    pc_choice = random.choice(list(choice_map.values()))
    
    result = get_result(player_choice, pc_choice)

    console.print(f"\nВи обрали: [bold]{player_choice}[/bold]")
    console.print(f"Компьютер обрав [bold]{pc_choice}[/bold]")
    console.print(f"Результат: {color_result(result)}\n")

    history.append({
        "player": player_choice,
        "computer": pc_choice,
        "result": result
    })

def show_history():
    console.clear()
    table = Table(title="Історія ігор")

    table.add_column("Раунд", justify="center")
    table.add_column("Гравець", justify="center")
    table.add_column("Компьютер", justify="center")
    table.add_column("Результат", justify="center")

    wins = loses = draws = 0

    for i, round_data in enumerate(history, start=1):
        result_colored = color_result(round_data["result"])

        if round_data["result"] == "Перемога":
            wins += 1
        elif round_data["result"] == "Поразка":
            loses += 1
        else:
            draws += 1
        
        table.add_row(str(i), round_data["player"], round_data["computer"], result_colored)

    console.print(table)

    console.print(
        Panel(
            f"[green]Перемог: {wins}[/green] "
            f"[red]Поразок: {loses}[/red] "
            f"[yellow]Нічиїх: {draws}[/yellow] ",
            title="Статистика",
            border_style="magenta"
        )
    )

    Prompt.ask("\nНатисніть Enter щоб повернутись в меню")


while True:
    show_menu()
    choice = Prompt.ask("Ваш вибір", choices=["1", "2", "3"])

    if choice == "1":
        game_play()
        Prompt.ask("Натисніть Enter щоб повернутись в меню")
    elif choice == "2":
        show_history()
    else:
        console.print("[bolt red]До побачення[/bolt red]")