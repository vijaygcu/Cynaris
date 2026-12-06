"""
main.py — Entry point for the CrewAI Market Research system.

Usage:
    python main.py                       # Interactive prompt for topic
    python main.py "Electric Vehicles"   # Pass topic as CLI argument
"""

import sys
import time
from pathlib import Path

from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich.rule import Rule
from rich.text import Text

import config

console = Console()


def print_banner() -> None:
    banner = Text()
    banner.append("🤖  CrewAI Market Research System\n", style="bold cyan")
    banner.append("Multi-Agent Pipeline: ", style="dim")
    banner.append(
        "Researcher → Analyst → Writer → Editor",
        style="bold white",
    )
    console.print(Panel(banner, border_style="cyan", padding=(1, 4)))
    console.print()


def print_config_summary(topic: str) -> None:
    console.print(Rule("[bold cyan]Configuration[/bold cyan]"))
    console.print(f"  [bold]Topic  :[/bold] {topic}")
    console.print(f"  [bold]Model  :[/bold] {config.OPENAI_MODEL}")
    console.print(
        f"  [bold]Search :[/bold] "
        + (
            "[green]Live web search enabled ✅[/green]"
            if config.USE_WEB_SEARCH
            else "[yellow]LLM knowledge only (set SERPER_API_KEY for live data)[/yellow]"
        )
    )
    console.print(f"  [bold]Output :[/bold] {config.OUTPUT_PATH.resolve()}")
    console.print()


def main() -> None:
    print_banner()

    # ── Validate credentials ──────────────────────────────────────────────────
    try:
        config.validate()
    except EnvironmentError as exc:
        console.print(f"[bold red]{exc}[/bold red]")
        sys.exit(1)

    # ── Get topic ─────────────────────────────────────────────────────────────
    if len(sys.argv) > 1:
        topic = " ".join(sys.argv[1:]).strip()
    else:
        topic = Prompt.ask(
            "[bold cyan]Enter the market research topic[/bold cyan]",
            default="Generative AI in Healthcare",
        ).strip()

    if not topic:
        console.print("[red]Topic cannot be empty.[/red]")
        sys.exit(1)

    print_config_summary(topic)

    console.print(Rule("[bold cyan]Starting Crew[/bold cyan]"))
    console.print(
        "[dim]The four agents will now collaborate sequentially. "
        "This typically takes 3–8 minutes depending on the model and topic.[/dim]\n"
    )

    # ── Run the crew ──────────────────────────────────────────────────────────
    start = time.perf_counter()

    # Import here to defer heavy CrewAI imports until after validation
    from crew import run_market_research  # noqa: PLC0415

    result = run_market_research(topic)

    elapsed = time.perf_counter() - start

    # ── Success output ────────────────────────────────────────────────────────
    console.print()
    console.print(Rule("[bold green]✅  Research Complete[/bold green]"))
    console.print(
        f"[green]Finished in {elapsed:.1f}s[/green]  |  "
        f"Report saved to [bold]{config.OUTPUT_PATH.resolve()}[/bold]"
    )
    console.print()

    # Print a preview of the first 30 lines
    output_path = Path(config.OUTPUT_PATH)
    if output_path.exists():
        lines = output_path.read_text(encoding="utf-8").splitlines()
        preview = "\n".join(lines[:30])
        console.print(
            Panel(
                preview + ("\n\n[dim]… (see full file for complete report)[/dim]" if len(lines) > 30 else ""),
                title="[bold]Report Preview[/bold]",
                border_style="green",
            )
        )


if __name__ == "__main__":
    main()
