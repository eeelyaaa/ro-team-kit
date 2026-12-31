#!/usr/bin/env bash
# Shows which tools are ready on this computer, and checks the guides for broken links.
# Installs nothing and changes nothing.
# Usage: bash scripts/doctor.sh
set -uo pipefail

root="$(cd "$(dirname "$0")/.." && pwd)"
py="$root/.venv/bin/python"
[ -x "$py" ] || py="$root/.venv/Scripts/python.exe"   # Windows venv layout
case "$(uname -s)" in MINGW*|MSYS*|CYGWIN*) win=1 ;; *) win=0 ;; esac
missing=0
if [ "$win" = 1 ]; then pip=".venv/Scripts/pip"; else pip=".venv/bin/pip"; fi

ok() { printf '  OK       %s\n' "$1"; }
no() { printf '  MISSING  %s: %s\n' "$1" "$2"; missing=$((missing+1)); }
note() { printf '  NOTE     %s\n' "$1"; }
opt() { # name, why
  if command -v "$1" >/dev/null 2>&1; then ok "$1 ($("$1" --version 2>/dev/null | head -1))"; else note "$1 not installed (optional): $2"; fi
}
# On Windows "python3" can be a shortcut to the Store that isn't Python, so try running it
anypy=""; for c in python python3; do if "$c" -c "import sys; sys.exit(sys.version_info < (3, 9))" >/dev/null 2>&1; then anypy="$c"; break; fi; done

echo "Needed"
if command -v git >/dev/null 2>&1; then ok "$(git --version)"; else no "git" "https://git-scm.com/downloads"; fi
if [ -n "$anypy" ]; then ok "$("$anypy" --version 2>&1)"; else no "Python 3.9 or newer" "https://www.python.org/downloads/"; fi

echo "Rojo toolchain (only if your game uses Rojo; see vault/roblox-docs/rojo-toolchain.md)"
opt rokit "see vault/roblox-docs/rojo-toolchain.md"
opt rojo "rokit add rojo-rbx/rojo, in the game repo"
opt wally "rokit add UpliftGames/wally, in the game repo"
opt selene "rokit add Kampfkarren/selene, in the game repo"
opt stylua "rokit add JohnnyMorganz/StyLua, in the game repo"

if [ -x "$root/.tools/luau-compile.exe" ] || [ -x "$root/.tools/luau-compile" ] || command -v luau-compile >/dev/null 2>&1; then ok "luau-compile (scripts/luau_check.py uses it)"; else echo "  NOTE     luau-compile not installed (optional): scripts/luau_check.py uses its built-in parser"; fi

echo "Roblox Studio"
if [ "$win" = 1 ]; then
  studio_exe="$(ls -1t "$LOCALAPPDATA"/Roblox/Versions/*/RobloxStudioBeta.exe 2>/dev/null | head -1)"
  if [ -n "$studio_exe" ]; then ok "Studio installed"; else no "Studio" "install Roblox Studio"; fi
  if tasklist 2>/dev/null | grep -qi RobloxStudioBeta; then ok "Studio is running"; else echo "  NOTE     Studio is not running, so MCP calls will time out"; fi
else
  if [ -d /Applications/RobloxStudio.app ]; then ok "Studio installed"; else no "Studio" "install Roblox Studio"; fi
  if [ -x /Applications/RobloxStudio.app/Contents/MacOS/StudioMCP ]; then ok "built-in Studio MCP binary"; else no "built-in Studio MCP binary" "update Roblox Studio"; fi
  if pgrep -x RobloxStudio >/dev/null 2>&1; then ok "Studio is running"; else echo "  NOTE     Studio isn't running, so MCP calls will time out"; fi
  if [ -d /Applications/RobloxStudioMCP.app ]; then echo "  NOTE     older separate Studio MCP app is installed; the built-in server replaces it"; fi
fi

echo "Models (only if you make your own)"
blender="$(command -v blender || ls -1d "/c/Program Files/Blender Foundation"/*/blender.exe /Applications/Blender.app/Contents/MacOS/Blender 2>/dev/null | tail -1)"
if [ -n "$blender" ]; then ok "Blender ($blender)"; else note "Blender not installed (optional): https://www.blender.org/download/"; fi

echo "Icons from PDFs (optional: scripts/extract_icons.py)"
if [ -x "$py" ] && "$py" -c "import pymupdf, PIL, numpy" >/dev/null 2>&1; then ok "pymupdf, pillow and numpy in .venv"; else note "not installed: python -m venv .venv, then $pip install pymupdf pillow numpy"; fi

echo "Audio (optional; see vault/roblox-docs/audio-tools-earshot-higgsfield.md)"
apy="$root/.venv-audio/bin/python"
[ -x "$apy" ] || apy="$root/.venv-audio/Scripts/python.exe"
if [ "$win" = 1 ]; then ahint="powershell -ExecutionPolicy Bypass -File scripts/setup_audio.ps1"; else ahint="python3.12 -m venv .venv-audio, then pip install earshot from GitHub (see the digest)"; fi
if [ -x "$apy" ] && "$apy" -c "import earshot" >/dev/null 2>&1; then
  ok "earshot in .venv-audio (makes and measures sound effects)"
  if "$apy" -c "import torch, transformers" >/dev/null 2>&1; then ok "earshot listening extra (describe, match, rank)"; else echo "  NOTE     earshot listening extra not installed (optional, about 3 GB; see the digest)"; fi
  if command -v claude >/dev/null 2>&1 && claude mcp get earshot >/dev/null 2>&1; then ok "earshot MCP registered"; else echo "  NOTE     earshot MCP not registered (optional; the command line works without it)"; fi
else
  echo "  NOTE     earshot not installed; sounds come from the Creator Store without it. To install: $ahint"
fi

echo "Vault and team files"
vpy="$anypy"
if [ -n "$vpy" ]; then "$vpy" "$root/scripts/vault_index.py" --check | sed 's/^/  /'; else echo "  NOTE     no Python found, so the vault and team files were not checked"; fi

echo "Connections for this folder (scripts/connect_tools.py; /setup-ro-team does it for you)"
if [ -e "/c/Program Files/ArtCraft/FigCraft/figcraft-cli.exe" ] || command -v figcraft-cli >/dev/null 2>&1; then ok "FigCraft installed"
elif [ -d /Applications/FigCraft.app ]; then note "FigCraft app installed. On a Mac your AI also needs the separate figcraft-cli zip from the same page"
else note "FigCraft not found (recommended, for designing the map and menus): https://github.com/storytold/figcraft/releases/latest"; fi
for n in Roblox_Studio figcraft; do
  if grep -qs "\"$n\"" "$root/.mcp.json"; then ok "$n connected here"
  elif command -v claude >/dev/null 2>&1 && (cd "$root" && claude mcp get "$n") >/dev/null 2>&1; then ok "$n connected in Claude Code"
  else note "$n not connected for this folder. Your AI tool may have it in its own settings: ask it to list its tools"; fi
done
echo "Needed and missing: $missing"
