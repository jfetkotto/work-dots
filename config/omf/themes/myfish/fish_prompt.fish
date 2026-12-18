# name: myfish
# Based on FishFace: fish, then cwd and git branch (green = clean, red = dirty)

function __myfish_git_branch
  command git symbolic-ref --short HEAD 2>/dev/null
  or command git rev-parse --short HEAD 2>/dev/null
end

function fish_prompt
  set -l blue (set_color -o blue)
  set -l yellow (set_color yellow)
  set -l normal (set_color normal)

  echo -n -s $blue '><(((">' $normal ' ' $yellow (prompt_pwd) $normal

  if command git rev-parse --is-inside-work-tree >/dev/null 2>&1
    set -l branch (__myfish_git_branch)
    set -l dirty (command git status --porcelain --ignore-submodules=dirty 2>/dev/null)
    if test (count $dirty) -gt 0
      set branch_color (set_color -o red)
    else
      set branch_color (set_color -o green)
    end
    echo -n -s ' ' $branch_color $branch $normal
  end

  echo -n -s ' ' $normal
end
