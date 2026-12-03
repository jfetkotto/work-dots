# tmux-style tab chooser (ctrl+t w): j/k or arrows to move, enter to select,
# 1-9 to jump, g/G for first/last, q or esc to cancel.
#
# Run as an overlay with remote control enabled:
#   launch --type=overlay --allow-remote-control kitten tab_chooser.py

import json
import os
import subprocess

from kittens.tui.handler import Handler
from kittens.tui.loop import Loop


def _kitten(*args: str) -> str:
    return subprocess.run(
        ["kitten", "@", *args], capture_output=True, text=True, check=True
    ).stdout


def _tabs_of_current_os_window() -> list[dict]:
    window_id = int(os.environ.get("KITTY_WINDOW_ID", "0"))
    data = json.loads(_kitten("ls"))
    for os_window in data:
        for tab in os_window["tabs"]:
            if any(w["id"] == window_id for w in tab["windows"]):
                return os_window["tabs"]
    return data[0]["tabs"] if data else []


class Chooser(Handler):
    def __init__(self, tabs: list[dict]) -> None:
        self.tabs = tabs
        self.selected = next(
            (i for i, t in enumerate(tabs) if t.get("is_active")), 0
        )
        self.chosen = None

    def initialize(self) -> None:
        self.cmd.set_cursor_visible(False)
        self.draw_screen()

    def finalize(self) -> None:
        self.cmd.set_cursor_visible(True)

    def draw_screen(self) -> None:
        self.cmd.clear_screen()
        self.print("  Select tab (j/k move, enter select, q cancel)")
        self.print("")
        for i, tab in enumerate(self.tabs):
            marker = "*" if tab.get("is_active") else " "
            line = f" {marker} {i + 1}: {tab['title']}"
            if i == self.selected:
                self.print(f"\x1b[7m{line.ljust(self.screen_size.cols)}\x1b[27m")
            else:
                self.print(line)

    def _move(self, delta: int) -> None:
        self.selected = max(0, min(len(self.tabs) - 1, self.selected + delta))
        self.draw_screen()

    def _choose(self, index: int) -> None:
        self.chosen = self.tabs[index]["id"]
        self.quit_loop(0)

    def on_text(self, text: str, in_bracketed_paste: bool = False) -> None:
        if text == "j":
            self._move(1)
        elif text == "k":
            self._move(-1)
        elif text == "g":
            self.selected = 0
            self.draw_screen()
        elif text == "G":
            self.selected = len(self.tabs) - 1
            self.draw_screen()
        elif text == "q":
            self.quit_loop(1)
        elif text.isdigit() and 1 <= int(text) <= len(self.tabs):
            self._choose(int(text) - 1)

    def on_key(self, key_event) -> None:
        if key_event.matches("down") or key_event.matches("ctrl+n"):
            self._move(1)
        elif key_event.matches("up") or key_event.matches("ctrl+p"):
            self._move(-1)
        elif key_event.matches("enter"):
            self._choose(self.selected)
        elif key_event.matches("esc") or key_event.matches("ctrl+c"):
            self.quit_loop(1)

    def on_resize(self, screen_size) -> None:
        self.screen_size = screen_size
        self.draw_screen()


def main(args: list[str]) -> None:
    tabs = _tabs_of_current_os_window()
    if not tabs:
        return
    handler = Chooser(tabs)
    Loop().loop(handler)
    if handler.chosen is not None:
        _kitten("focus-tab", "--match", f"id:{handler.chosen}")


if __name__ == "__main__":
    main([])
