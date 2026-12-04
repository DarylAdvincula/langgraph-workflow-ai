from contextlib import contextmanager
from collections.abc import Generator

from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from rich.rule import Rule
from rich.status import Status
from rich.theme import Theme

console = Console(
    theme=Theme(
        {
            "user": "bold green",
            "agent": "bold cyan",
            "warn": "bold orange1",
            "dim": "grey50",
            "error": "bold red",
        }
    )
)

# Tracks the active spinner so confirm() can pause it while asking for input.
_status: Status | None = None


def banner(model_name: str | None = None) -> None:
    subtitle = f"model: {model_name}" if model_name else None
    console.print(
        Panel(
            "[agent]workflow-ai[/]\n[dim]Type [bold]/help[/] for commands, [bold]bye[/] to quit[/]",
            subtitle=subtitle,
            border_style="cyan",
        )
    )


def help_text() -> None:
    console.print(
        Panel(
            "[bold]/clear[/]  start a new conversation\n"
            "[bold]/help[/]   show this help\n"
            "[bold]bye[/]     quit (also: exit, quit, Ctrl+C)",
            title="Commands",
            border_style="grey50",
        )
    )


def ask_user() -> str:
    """Prompt for a message. Returns '' on blank input."""
    return console.input("[user]you ❯[/] ").strip()


def _preserve_newlines(text: str) -> str:
    """Rich's Markdown turns single newlines into spaces. Append a hard
    line break (two trailing spaces) to each line, except inside code fences."""
    lines = text.split("\n")
    out: list[str] = []
    in_fence = False
    for i, line in enumerate(lines):
        if line.lstrip().startswith(("```", "~~~")):
            in_fence = not in_fence
            out.append(line)
            continue
        next_has_text = i + 1 < len(lines) and lines[i + 1].strip() != ""
        if not in_fence and line.strip() and next_has_text:
            line += "  "
        out.append(line)
    return "\n".join(out)


def show_reply(content: str | list) -> None:
    if isinstance(content, list):  # some providers return content blocks
        content = "".join(
            block if isinstance(block, str) else block.get("text", "")
            for block in content
        )
    console.print(
        Panel(
            Markdown(_preserve_newlines(content) if content else "*(empty response)*"),
            title="[agent]assistant[/]",
            title_align="left",
            border_style="cyan",
            padding=(0, 1),
        )
    )


def show_error(error: Exception) -> None:
    console.print(
        Panel(
            f"{type(error).__name__}: {error}",
            title="[error]error[/]",
            title_align="left",
            border_style="red",
        )
    )


def notice(message: str) -> None:
    console.print(f"[dim]{message}[/]")


def separator() -> None:
    console.print(Rule(style="grey23"))


@contextmanager
def thinking(message: str = "Thinking...") -> Generator[None, None, None]:
    global _status
    _status = console.status(f"[dim]{message}[/]", spinner="dots")
    _status.start()
    try:
        yield
    finally:
        _status.stop()
        _status = None


def confirm(message: str | None = None) -> bool:
    message = message or "Confirm?"

    # Pause the spinner so it doesn't fight with the input prompt.
    resume = _status is not None
    if resume:
        _status.stop()

    try:
        while True:
            answer = console.input(f"[warn]⚠ {message} (y/n)[/] ").strip().lower()
            if answer in ("y", "yes"):
                return True
            if answer in ("n", "no"):
                return False
            console.print("[dim]Please answer y or n.[/]")
    finally:
        if resume:
            _status.start()
