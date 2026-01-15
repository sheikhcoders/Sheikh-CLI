#!/usr/bin/env python3
# src/sheikh/main.py
import typer
from rich.console import Console
from sheikh.router import AgentRouter

app = typer.Typer()
console = Console()
router = AgentRouter()

@app.command()
def main(
    prompt: str = typer.Argument(..., help="The prompt to send to the agent.")
):
    """
    Sheikh: An extensible, terminal-first agentic tool.
    """
    with console.status("[bold green]Sheikh is thinking...[/bold green]"):
        response = router.get_response(prompt)
    console.print(f"[bold green]Sheikh says:[/bold green] {response}")

if __name__ == "__main__":
    app()
