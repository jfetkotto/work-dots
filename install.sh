#!/usr/bin/env bash
# Symlink everything under ./config into ${XDG_CONFIG_HOME:-~/.config}.
# Existing real files are moved aside to <name>.bak before linking.
# Safe to re-run. Use --dry-run to preview.
set -euo pipefail

repo="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
src="$repo/config"
dest="${XDG_CONFIG_HOME:-$HOME/.config}"
dry=0
[[ "${1:-}" == "--dry-run" ]] && dry=1

run() { if (( dry )); then echo "  $*"; else "$@"; fi; }

while IFS= read -r -d '' file; do
  rel="${file#"$src"/}"
  target="$dest/$rel"

  if [[ -L "$target" && "$(readlink "$target")" == "$file" ]]; then
    echo "ok      $rel"
    continue
  fi

  run mkdir -p "$(dirname "$target")"
  if [[ -e "$target" || -L "$target" ]]; then
    bak="$target.bak"
    [[ -e "$bak" || -L "$bak" ]] && bak="$target.bak.$(date +%Y%m%d%H%M%S)"
    echo "backup  $target -> $bak"
    run mv "$target" "$bak"
  fi
  echo "link    $rel"
  run ln -s "$file" "$target"
done < <(find "$src" -type f ! -name .DS_Store -print0)
