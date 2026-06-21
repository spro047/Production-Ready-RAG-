"""Main interactive application loop for ORBIT-RAG."""

from __future__ import annotations

import sys
import signal
from typing import NoReturn

from rich.markdown import Markdown
from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from rich.align import Align
from rich.live import Live
from rich.spinner import Spinner
from rich.rule import Rule

from prompt_toolkit import PromptSession
from prompt_toolkit.history import FileHistory
from prompt_toolkit.auto_suggest import AutoSuggestFromHistory
from prompt_toolkit.key_binding import KeyBindings
import shutil

from orbit_rag.theme import (
    console,
    PROMPT_STYLE,
    ACCENT,
    SUBTLE,
    TEXT,
    TEXT_BRIGHT,
    SURFACE,
    MUTED,
    GREEN,
    BG,
    header_text,
    user_label,
    assistant_label,
    thinking_label,
    error_label,
)
from orbit_rag.commands import dispatch
from orbit_rag.rag.engine import RAGEngine

from pathlib import Path


def _ensure_data_dir():
    """Create ~/.orbit-rag/ for history, memory, config."""
    Path.home().joinpath(".orbit-rag").mkdir(exist_ok=True)


def _build_welcome() -> None:
    """Print the splash screen when the app starts."""
    console.clear()
    console.print(header_text())

    info = Table.grid(padding=(0, 1))
    info.add_column(style=str(SUBTLE))
    info.add_column(style=str(TEXT))
    info.add_row("●", "Type a question or use /commands")
    info.add_row("●", "/help  to see available commands")
    info.add_row("●", "/exit  to quit")

    console.print(Panel(
        Align.left(info),
        border_style=str(MUTED),
        padding=(1, 2),
    ))
    console.print()


def _show_thinking() -> None:
    """Display a brief thinking indicator (non-blocking)."""
    console.print(thinking_label())


def _render_answer(result: dict) -> None:
    """Print the assistant's answer with sources."""
    # Assistant label
    console.print(assistant_label())

    # Answer body as markdown
    md = Markdown(result["answer"], code_theme="monokai")
    console.print(md)

    # Sources
    sources = result.get("sources", [])
    if sources:
        console.print()
        src_table = Table.grid(padding=(0, 2))
        src_table.add_column(style=f"bold {ACCENT}")
        src_table.add_column(style=str(SUBTLE))
        for s in sources:
            src_table.add_row("📎", f"{s['file']} — {s['section']}")
        console.print(Panel(
            Align.left(src_table),
            title="[bold]Sources[/bold]",
            border_style=str(MUTED),
            padding=(1, 2),
        ))

    console.print()


def _handle_user_query(text: str, engine: RAGEngine) -> None:
    """Process a non-command user input: run through RAG pipeline."""
    if not text.strip():
        return

    # Show thinking indicator
    _show_thinking()

    # Run the RAG pipeline (blocking call — real impl would stream)
    result = engine.query(text)

    # Render the answer
    _render_answer(result)





def run() -> NoReturn:
    """Start the ORBIT-RAG interactive session."""
    _ensure_data_dir()
    signal.signal(signal.SIGINT, signal.SIG_DFL)  # Ctrl+C → clean exit

    engine = RAGEngine()
    history_path = str(Path.home() / ".orbit-rag" / "history.txt")

    # Prompt-toolkit session with history + auto-suggest
    bindings = KeyBindings()

    @bindings.add("c-c")
    def _(event):
        """Ctrl+C exits."""
        event.app.exit()

    session = PromptSession(
        history=FileHistory(history_path),
        auto_suggest=AutoSuggestFromHistory(),
        key_bindings=bindings,
        style=PROMPT_STYLE,
    )

    # ── Show welcome ──────────────────────────────────────
    _build_welcome()

    # ── Main loop ─────────────────────────────────────────
    while True:
        try:
            text = session.prompt(
                "\n> ",
                style=PROMPT_STYLE,
            )
        except (EOFError, KeyboardInterrupt):
            console.print()
            break

        text = text.strip()
        if not text:
            continue

        # Check for slash commands
        if text.startswith("/"):
            should_exit = dispatch(text, engine)
            if should_exit:
                break
            continue

        # Regular query
        _handle_user_query(text, engine)

    # ── Shutdown ──────────────────────────────────────────
    console.print()
    farewell = Panel(
        Align.left(
            Text("Session saved.  Run orbit-rag again to resume.",
                 style=str(SUBTLE))
        ),
        border_style=str(MUTED),
        padding=(1, 2),
    )
    console.print(farewell)
    console.print()
    engine.memory.close()
    sys.exit(0)
