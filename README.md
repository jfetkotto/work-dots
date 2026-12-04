# dots

Personal configs for kitty, helix, and mitos.

## Install

    git clone <repo-url> ~/proj/dots
    cd ~/proj/dots
    ./install.sh --dry-run   # preview
    ./install.sh

Every file under `config/` is symlinked into `${XDG_CONFIG_HOME:-~/.config}`,
so edits in either place land in the repo. Existing files are moved to
`<name>.bak`. Re-running is safe.

## Contents

- `config/kitty`: kitty.conf, themes, and the kitten scripts (resize_pane, tab_bar, tab_chooser)
- `config/helix`: config, languages, themes
- `config/mitos`: config, languages, themes, snippets (migrated from helix)

Requires Hack Nerd Font Mono for kitty.
