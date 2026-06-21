"""OpenCode-inspired theme constants for ORBIT-RAG.

All colours are plain strings (Rich markup or Style(color=...))
so they work across Rich versions without needing the low-level
Color constructor."""

from __future__ import annotations

from rich.style import Style
from rich.text import Text
from rich.panel import Panel
from rich.table import Table
from rich.align import Align
from rich.console import Console

# ── Palette ──────────────────────────────────────────────
# OpenCode uses amber/orange as its accent.  We borrow that
# and extend it to a full set of semantic colours.
#
# Each value is a string usable directly in Rich markup strings
# like "[#FF6B35]text[/]" or as Style(color="...").

ACCENT = "#FF6B35"          # orange — primary accent
ACCENT_DIM = "#CC5529"       # dimmed accent
SUBTLE = "#6B6B6B"           # secondary text
MUTED = "#4A4A4A"            # borders, dividers
SURFACE = "#2D2D2D"          # card background
BG = "#1A1A1A"               # terminal background
TEXT = "#E0E0E0"             # body text
TEXT_BRIGHT = "#FFFFFF"      # headings, emphasis
GREEN = "#4CAF50"            # success / online
YELLOW = "#FFC107"           # warning
RED = "#F44336"              # error
BLUE = "#42A5F5"             # info / links
CODE_BG = "#252525"          # code block background

# ── Shared console ───────────────────────────────────────
console = Console(highlight=False, color_system="truecolor")

# If the terminal background is dark enough, Rich auto-detection
# handles it.  We do NOT force a specific theme because the user's
# terminal probably already has a dark background — we just supply
# the accent layer on top.

# ── Style presets ────────────────────────────────────────

def header_text() -> Text:
    """Return the ORBIT-RAG ASCII header."""
    t = Text()
    t.append("\n")
    t.append("  ╭━━━╮╭━━━┳━━━╮╭━━╮╭━━━┳━━━┳━━━╮\n", style=Style(color=ACCENT))
    t.append("  ┃╭━╮┃┃╭━╮┃╭━╮┃┃╭╮┃┃╭━╮┃╭━╮┃╭━━╯\n", style=Style(color=ACCENT))
    t.append("  ┃┃╱┃┃┃┃╱┃┃┃╱┃┃┃╰╯╰┫┃╱┃┃┃╱┃┃╰━━╮\n", style=Style(color=ACCENT))
    t.append("  ┃┃╱┃┃┃┃╱┃┃┃╱┃┃┃╭━╮┃┃╱┃┃┃╱┃┃╭━━╯\n", style=Style(color=ACCENT))
    t.append("  ┃╰━╯┃┃╰━╯┃╰━╯┃┃╰━╯┃╰━╯┃╰━╯┃┃\n", style=Style(color=ACCENT))
    t.append("  ╰━━╮┃╰━━━┻━━━╯╰━━━┻━━━┻━━━┻╯\n", style=Style(color=ACCENT))
    t.append("  ╱╱╱╰╯                                 v0.1.0\n", style=Style(color=SUBTLE))
    return t


def status_bar_line(text: str = "") -> str:
    """Horizontal rule used as a status separator."""
    return f"─── {text} " if text else "─" * 40


def user_label() -> Text:
    return Text(" You ", style=Style(bold=True, color=TEXT_BRIGHT))


def assistant_label() -> Text:
    return Text(" ORBIT-RAG ", style=Style(bold=True, color=ACCENT))


def system_label() -> Text:
    return Text(" ● ", style=Style(bold=True, color=ACCENT))


def error_label() -> Text:
    return Text(" ✗ ", style=Style(bold=True, color=RED))


def warning_label() -> Text:
    return Text(" ⚠ ", style=Style(bold=True, color=YELLOW))


def thinking_label() -> Text:
    t = Text()
    t.append("  ● ", style=Style(color=ACCENT))
    t.append("Thinking...", style=Style(color=SUBTLE, italic=True))
    return t


# ── Prompt-toolkit styles ───────────────────────────────
# These style the input area (the line where the user types).
# prompt_toolkit requires a Style object, not a dict.

from prompt_toolkit.styles import Style as PtStyle

PROMPT_STYLE = PtStyle.from_dict({
    "prompt": "bold #FF6B35",
    "user-input": "bold #E0E0E0",
    "status": "#6B6B6B italic",
    "bottom-toolbar": "bg:#2D2D2D #E0E0E0",
    "bottom-toolbar.status": "#6B6B6B",
})
