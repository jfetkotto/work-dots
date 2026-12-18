# tmux-style rotate-window: `kitten rotate_panes.py [forward|backward]`.
#
# Cycles every pane one slot through the layout order. kitty's own
# move_window only swaps with a neighbour, so we rotate the group list.

from kittens.tui.handler import result_handler


def main(args: list[str]) -> str:
    return ""


@result_handler(no_ui=True)
def handle_result(args: list[str], answer: str, target_window_id: int, boss) -> None:
    tab = boss.active_tab
    if tab is None:
        return
    groups = tab.windows.groups
    if len(groups) < 2:
        return
    backward = len(args) > 1 and args[1] == "backward"
    if backward:
        groups.insert(0, groups.pop())
    else:
        groups.append(groups.pop(0))
    tab.relayout()
