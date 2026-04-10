from rich.console import Console
from rich.table import Table
console = Console()

table = Table(title="Список студентів")
table.add_column("Імя", style="cyan")
table.add_column("Курсовий проект", style="magenta")

table.add_row("Антон", "Чат-бот")
table.add_row("Марія", "Гра на Python")

console.print(table)



# from art import *

# tprint("Hello")

# art_text = text2art("Hello", font="black", chr_ignore=True)

# randar()