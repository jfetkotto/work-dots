# tmux-style resize-pane: `kitten resize_pane.py {left|right|up|down} [amount]`.
#
# Like tmux, the direction says which way the pane's border moves. The border
# that moves is the pane's right/bottom one when a neighbour exists there,
# otherwise its left/top one. kitty's resize_window only grows or shrinks the
# active pane, so we pick narrower/wider (taller/shorter) from the neighbours.

from kittens.tui.handler import result_handler


def main(args: list[str]) -> str:
    return ""


@result_handler(no_ui=True)
def handle_result(args: list[str], answer: str, target_window_id: int, boss) -> None:
    tab = boss.active_tab
    window = boss.window_id_map.get(target_window_id)
    if tab is None or window is None:
        return
    direction = args[1]
    amount = int(args[2]) if len(args) > 2 else 3
    neighbors = tab.current_layout.neighbors_for_window(window, tab.windows)
    has_right = bool(neighbors.get("right"))
    has_bottom = bool(neighbors.get("bottom"))
    if direction == "left":
        quality = "narrower" if has_right else "wider"
    elif direction == "right":
        quality = "wider" if has_right else "narrower"
    elif direction == "up":
        quality = "shorter" if has_bottom else "taller"
    elif direction == "down":
        quality = "taller" if has_bottom else "shorter"
    else:
        return
    # Nothing to resize against when the pane has no neighbours at all.
    if not any(neighbors.get(side) for side in ("left", "right", "top", "bottom")):
        return
    tab.resize_window(quality, amount)
