# tmux-style tab bar: " λ " on the left, window names, status-right on the right.
# Colours mirror the tmux config (colour01 red, colour02 green, colour04 blue,
# colour06 cyan) using the values from current-theme.conf.

import os
import platform
from datetime import datetime
from zoneinfo import ZoneInfo

from kitty.fast_data_types import Screen, add_timer
from kitty.tab_bar import DrawData, ExtraData, TabBarData

BG = 0x1C1917
RED = 0xDE6E7C
GREEN = 0x819B69
BLUE = 0x6099C0
CYAN = 0x66A5AD

LONDON = ZoneInfo("Europe/London")
HOST = platform.node()

_timer_started = False
LOG = os.path.expanduser("~/.config/kitty/tab_bar.log")


def _rgb(value: int) -> int:
    return (value << 8) | 2


def _refresh_clock(timer_id=None) -> None:
    try:
        from kitty.boss import get_boss

        for tm in get_boss().all_tab_managers:
            tm.update_tab_bar_data()
            tm.mark_tab_bar_dirty()
    except Exception:
        import traceback

        with open(LOG, "a") as f:
            f.write(traceback.format_exc() + "\n")


def _start_timer() -> None:
    global _timer_started
    if not _timer_started:
        _timer_started = True
        add_timer(_refresh_clock, 5.0, True)


def _status_segments(tab: TabBarData) -> list[tuple[int, str]]:
    now = datetime.now()
    london = datetime.now(LONDON)
    segments = [
        (RED, f" {HOST} //"),
        (CYAN, f" {now.strftime('%b %d %Y')} //"),
        (BLUE, f" {london.strftime('%H:%M')} "),
    ]
    return segments


def _tab_count(tab: TabBarData) -> int:
    try:
        from kitty.boss import get_boss

        for tm in get_boss().all_tab_managers:
            if tm.tab_for_id(tab.tab_id) is not None:
                return max(len(tm.tabs), 1)
    except Exception:
        pass
    return 1


def draw_tab(
    draw_data: DrawData,
    screen: Screen,
    tab: TabBarData,
    before: int,
    max_title_length: int,
    index: int,
    is_last: bool,
    extra_data: ExtraData,
) -> int:
    _start_timer()
    cursor = screen.cursor
    cursor.bg = _rgb(BG)
    cursor.bold = False
    cursor.italic = False

    if index == 1:
        cursor.fg = _rgb(BLUE)
        screen.draw(" λ ")

    segments = _status_segments(tab)
    width = sum(len(text) for _, text in segments)

    # Reserve room for the lambda and the status so long tab names get
    # truncated instead of pushing the status off the bar.
    n = _tab_count(tab)
    share = (screen.columns - width - 3) // n
    available = screen.columns - width - screen.cursor.x
    limit = max(min(max_title_length, share, available), 4)

    cursor.fg = _rgb(RED if tab.is_active else GREEN)
    title = f" {tab.title} "
    if len(title) > limit:
        title = title[: limit - 2] + "… "
    screen.draw(title)

    if is_last:
        target = screen.columns - width
        if target >= screen.cursor.x:
            cursor.bg = _rgb(BG)
            screen.draw(" " * (target - screen.cursor.x))
            for colour, text in segments:
                cursor.fg = _rgb(colour)
                screen.draw(text)

    return screen.cursor.x
