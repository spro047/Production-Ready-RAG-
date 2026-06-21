"""Handlers for ORBIT-RAG slash commands."""

from __future__ import annotations

from typing import Callable

from rich.table import Table
from rich.panel import Panel
from rich.text import Text
from rich.markdown import Markdown
from rich.align import Align

from orbit_rag.theme import (
    console,
    ACCENT,
    SUBTLE,
    TEXT,
    SURFACE,
    TEXT_BRIGHT,
    MUTED,
    GREEN,
    YELLOW,
    BG,
)


def cmd_help(_args: str, _engine):
    """Show available commands."""
    table = Table(
        box=None,
        padding=(0, 2, 0, 0),
        show_header=False,
    )
    table.add_column("cmd", style=f"bold {ACCENT}", no_wrap=True)
    table.add_column("desc", style=str(SUBTLE))
    cmds = [
        ("/help", "Show this help message"),
        ("/ingest <path>", "Ingest documents from a file or directory"),
        ("/search <query>", "Search the knowledge base"),
        ("/stats", "Show system statistics"),
        ("/history", "Show conversation history"),
        ("/models", "Show available models"),
        ("/clear", "Clear the screen"),
        ("/exit", "Exit ORBIT-RAG"),
    ]
    for cmd, desc in cmds:
        table.add_row(cmd, desc)
    out = Panel(
        Align.left(table),
        title="[bold]Commands[/bold]",
        border_style=str(MUTED),
        padding=(1, 2),
    )
    console.print(out)


def cmd_ingest(args: str, engine):
    """Ingest documents from a path."""
    if not args.strip():
        console.print(
            f"  [{YELLOW}]Usage:[/] /ingest <file_or_directory_path>"
        )
        return
    console.print(f"  ● [{SUBTLE}]Ingesting:[/] {args.strip()}")
    # Delegate to engine (stub for now)
    result = engine.ingest(args.strip())
    console.print(f"  [{GREEN}]✓[/] {result}")


def cmd_search(args: str, engine):
    """Search the knowledge base."""
    if not args.strip():
        console.print(
            f"  [{YELLOW}]Usage:[/] /search <query>"
        )
        return
    console.print(f"  ● [{SUBTLE}]Searching for:[/] {args.strip()}")
    results = engine.search(args.strip())
    if not results:
        console.print(f"  [{YELLOW}]No results found.[/]")
        return
    for i, r in enumerate(results, 1):
        console.print(
            f"  {i}. [{TEXT}]{r['text'][:120]}[/] "
            f"[{SUBTLE}](score: {r['score']:.2f})[/]"
        )


def cmd_stats(_args: str, engine):
    """Show system statistics."""
    stats = engine.get_stats()
    table = Table(box=None, padding=(0, 2, 0, 0), show_header=False)
    table.add_column("key", style=f"bold {TEXT_BRIGHT}", no_wrap=True)
    table.add_column("value", style=str(SUBTLE))
    for k, v in stats.items():
        table.add_row(k.replace("_", " ").title(), str(v))
    out = Panel(
        Align.left(table),
        title="[bold]System Stats[/bold]",
        border_style=str(MUTED),
        padding=(1, 2),
    )
    console.print(out)


def cmd_history(_args: str, engine):
    """Show conversation history."""
    history = engine.get_history()
    if not history:
        console.print(f"  [{SUBTLE}]No conversation history.[/]")
        return
    for i, entry in enumerate(history, 1):
        console.print(
            f"  [{SUBTLE}]#{i}[/] [{TEXT}]Q:[/] {entry['question']}"
        )
        console.print(
            f"       [{SUBTLE}]A:[/] {entry['answer'][:150]}"
        )


def cmd_models(_args: str, engine):
    """Show available models."""
    models = engine.get_models()
    table = Table(
        box=None,
        padding=(0, 2, 0, 0),
        show_header=False,
    )
    table.add_column("", style=f"bold {ACCENT}", no_wrap=True)
    table.add_column("Model", style=str(TEXT))
    table.add_column("Status", style=str(GREEN))
    for m in models:
        table.add_row("●", m["name"], m["status"])
    out = Panel(
        Align.left(table),
        title="[bold]Models[/bold]",
        border_style=str(MUTED),
        padding=(1, 2),
    )
    console.print(out)


def cmd_clear(_args: str, _engine):
    """Clear the screen."""
    console.clear()


# ── Command registry ────────────────────────────────────

CommandHandler = Callable[[str, object], None]

COMMANDS: dict[str, tuple[CommandHandler, str]] = {
    "/help": (cmd_help, "Show available commands"),
    "/ingest": (cmd_ingest, "Ingest documents from a path"),
    "/search": (cmd_search, "Search the knowledge base"),
    "/stats": (cmd_stats, "Show system statistics"),
    "/history": (cmd_history, "Show conversation history"),
    "/models": (cmd_models, "Show available models"),
    "/clear": (cmd_clear, "Clear the screen"),
    "/exit": (lambda *_: None, "Exit ORBIT-RAG"),
}


def dispatch(cmd_line: str, engine) -> bool:
    """Dispatch a slash command.  Returns True if the session should exit."""
    parts = cmd_line.strip().split(maxsplit=1)
    cmd = parts[0].lower()
    args = parts[1] if len(parts) > 1 else ""

    handler = COMMANDS.get(cmd)
    if handler is None:
        console.print(
            f"  [{YELLOW}]Unknown command:[/] {cmd}\n"
            f"  Type /help to see available commands."
        )
        return False

    if cmd == "/exit":
        return True

    handler[0](args, engine)
    return False
