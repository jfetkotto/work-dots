# dots

Personal configs for kitty, helix, mitos, and fish (with Oh My Fish).

## Install

    git clone git@github.com:jfetkotto/work-dots.git ~/proj/work-dots
    cd ~/proj/work-dots
    ./install.sh --dry-run   # preview
    ./install.sh

Every file under `config/` is symlinked into `${XDG_CONFIG_HOME:-~/.config}`,
so edits in either place land in the repo. Existing files are moved to
`<name>.bak`. Re-running is safe.

## Contents

- `config/kitty`: kitty.conf, themes, and the kitten scripts (resize_pane, tab_bar, tab_chooser)
- `config/helix`: config, languages, themes
- `config/fish`: config.fish
- `config/omf`: Oh My Fish bundle, channel, theme, and the custom `myfish` prompt theme
- `config/mitos`: config, languages, themes, snippets (migrated from helix)

Requires Hack Nerd Font Mono for kitty.

## Fish and Oh My Fish

Oh My Fish itself is not stored here, so install it before linking the config.
On a fresh machine, run these in order:

    brew install fish
    curl https://raw.githubusercontent.com/oh-my-fish/oh-my-fish/master/bin/install | fish
    git clone git@github.com:jfetkotto/work-dots.git ~/proj/work-dots
    cd ~/proj/work-dots
    ./install.sh
    fish -c 'omf install'
    fish -c 'omf theme myfish'

1. The Oh My Fish installer creates `~/.local/share/omf`, `~/.config/omf` and
   `~/.config/fish/conf.d/omf.fish`.
2. `./install.sh` then backs up the default `~/.config/omf/*` and
   `~/.config/fish/config.fish` to `.bak` and symlinks the versions in this repo.
3. `omf install` fetches the bundle, and `omf theme myfish` activates the custom
   prompt theme (its source is `config/omf/themes/myfish/fish_prompt.fish`).

To make fish your login shell, add it to `/etc/shells` and switch:

    echo /opt/homebrew/bin/fish | sudo tee -a /etc/shells
    chsh -s /opt/homebrew/bin/fish
