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

    # cd - / cd -N like zsh with Oh My Zsh's auto_pushd, pushd_ignore_dups and
    # pushdminus. Replaces fish's cd, sharing its history ($dirprev) so that
    # prevd, nextd, dirh and cdh keep working.
    function cd --description 'Change directory, with zsh-style cd -N'
        set -l previous $PWD
        set -l target $argv
        set -l from_history 0

        if test (count $argv) -eq 1; and string match -qr '^-[0-9]*$' -- $argv[1]
            set -l n (string sub -s 2 -- $argv[1])
            test -n "$n"; or set n 1
            if test $n -eq 0
                set target $PWD
            else if test $n -le (count $dirprev)
                set -l index (math (count $dirprev) - $n + 1)
                set target $dirprev[$index]
            else
                echo "cd: no such entry in directory history: $argv[1]" >&2
                return 1
            end
            set from_history 1
        end

        builtin cd $target
        or return

        # Like fish's own cd, leave the history alone in command substitutions
        status is-command-substitution; and return 0

        if test "$PWD" != "$previous"
            # Most recent last, without duplicates or the current directory
            set -l history_dirs
            for dir in $dirprev
                contains -- $dir $previous $PWD; or set -a history_dirs $dir
            end
            set -a history_dirs $previous
            set -q history_dirs[26]; and set -e history_dirs[1]
            set -g dirprev $history_dirs
            set -g dirnext
            set -g __fish_cd_direction prev
        end

        test $from_history -eq 1; and string replace -r "^$(string escape --style=regex -- $HOME)(?=/|\$)" '~' -- $PWD
        return 0
    end

    # Tab after "cd -" lists the history, numbered for cd -N
    function __cd_history_entries
        set -l n 0
        for dir in $dirprev[-1..1]
            set n (math $n + 1)
            printf '%s\t%s\n' -$n (string replace -r "^$(string escape --style=regex -- $HOME)(?=/|\$)" '~' -- $dir)
        end
    end
    complete -c cd -k -n 'string match -qr "^-[0-9]*\$" -- (commandline -ct)' -a '(__cd_history_entries)'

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
