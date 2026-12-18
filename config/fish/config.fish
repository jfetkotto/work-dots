# Homebrew (from .zprofile)
/opt/homebrew/bin/brew shellenv | source

# PATH (from .zshrc, .zshenv)
fish_add_path --path --move $HOME/.cargo/bin $HOME/go/bin $HOME/.local/bin

if status is-interactive
    alias python3 /opt/homebrew/bin/python3
    alias pip3 /opt/homebrew/bin/pip3
    alias top 'TERM=xterm-256color top'

    # Directory/listing aliases (from Oh My Zsh lib/directories.zsh)
    alias l 'ls -lah'
    alias lsa 'ls -lah'
    alias ll 'ls -lh'
    alias la 'ls -lAh'
    alias md 'mkdir -p'
    alias rd rmdir
    alias .. 'cd ..'
    alias ... 'cd ../..'
    alias .... 'cd ../../..'
    alias ..... 'cd ../../../..'

    # Git abbreviations (from the Oh My Zsh git plugin)
    abbr -a gss 'git status --short'
    abbr -a g 'git'
    abbr -a ga 'git add'
    abbr -a gaa 'git add --all'
    abbr -a gb 'git branch'
    abbr -a gba 'git branch --all'
    abbr -a gc 'git commit --verbose'
    abbr -a gcam 'git commit --all --message'
    abbr -a gcmsg 'git commit --message'
    abbr -a gco 'git checkout'
    abbr -a gcb 'git checkout -b'
    abbr -a gd 'git diff'
    abbr -a gds 'git diff --staged'
    abbr -a gf 'git fetch'
    abbr -a gl 'git pull'
    abbr -a gp 'git push'
    abbr -a gpf 'git push --force-with-lease'
    abbr -a glog 'git log --oneline --decorate --graph'
    abbr -a gst 'git status'
    abbr -a gsw 'git switch'
    abbr -a gswc 'git switch --create'
    abbr -a grb 'git rebase'
    abbr -a grs 'git restore'
    abbr -a gsta 'git stash push'
    abbr -a gstp 'git stash pop'
    abbr -a gm 'git merge'
end
