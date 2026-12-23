# tmux-style tab bar: " λ " on the left, window names, status-right on the right.
# Colours mirror the tmux config (colour01 red, colour02 green, colour04 blue,
# colour06 cyan) and are read from the active kitty theme on every draw.

import os
import platform
from datetime import datetime
from zoneinfo import ZoneInfo

from kitty.fast_data_types import Screen, add_timer, get_options
from kitty.tab_bar import DrawData, ExtraData, TabBarData, as_rgb
from kitty.utils import color_as_int

LONDON = ZoneInfo("Europe/London")
HOST = platform.node()

_timer_started = False
LOG = os.path.expanduser("~/.config/kitty/tab_bar.log")


def _theme_colours() -> tuple[int, int, int, int, int]:
    opts = get_options()
    colours = (opts.background, opts.color1, opts.color2, opts.color4, opts.color6)
    return tuple(as_rgb(color_as_int(c)) for c in colours)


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


def _status_segments(red: int, cyan: int, blue: int) -> list[tuple[int, str]]:
    now = datetime.now()
    london = datetime.now(LONDON)
    segments = [
        (red, f" {HOST} //"),
        (cyan, f" {now.strftime('%b %d %Y')} //"),
        (blue, f" {london.strftime('%H:%M')} "),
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
    bg, red, green, blue, cyan = _theme_colours()
    cursor = screen.cursor
    cursor.bg = bg
    cursor.bold = False
    cursor.italic = False

    if index == 1:
        cursor.fg = blue
        screen.draw(" λ ")

    segments = _status_segments(red, cyan, blue)
    width = sum(len(text) for _, text in segments)

    # Reserve room for the lambda and the status so long tab names get
    # truncated instead of pushing the status off the bar.
    n = _tab_count(tab)
    share = (screen.columns - width - 3) // n
    available = screen.columns - width - screen.cursor.x
    limit = max(min(max_title_length, share, available), 4)

    cursor.fg = red if tab.is_active else green
    title = f" {tab.title} "
    if len(title) > limit:
        title = title[: limit - 2] + "… "
    screen.draw(title)

    if is_last:
        target = screen.columns - width
        if target >= screen.cursor.x:
            cursor.bg = bg
            screen.draw(" " * (target - screen.cursor.x))
            for colour, text in segments:
                cursor.fg = colour
                screen.draw(text)

    return screen.cursor.x
