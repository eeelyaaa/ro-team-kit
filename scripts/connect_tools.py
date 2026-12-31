#!/usr/bin/env python3
"""Connect Roblox Studio and FigCraft to your AI tool, for this folder only.

  python scripts/connect_tools.py                    show what would be written, change nothing
  python scripts/connect_tools.py --write            write it
  python scripts/connect_tools.py --figcraft PATH    where figcraft-cli is, if it isn't found by itself

It writes the project settings of three AI tools, and keeps whatever else is in them:
  .mcp.json                Claude Code (terminal and desktop app)
  .codex/config.toml       Codex (ChatGPT)
  .agents/mcp_config.json  Antigravity (Gemini)
They hold paths of this computer, so Git ignores them. To undo: remove "figcraft" and "Roblox_Studio" from them.
It installs nothing. Standard library only.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WIN, MAC = os.name == "nt", sys.platform == "darwin"


def find_figcraft(given):
    exe = "figcraft-cli.exe" if WIN else "figcraft-cli"
    if given:
        p = Path(given).expanduser()
        spots = [p / exe if p.is_dir() else p]
    else:
        spots = [Path(os.environ[v]) / "ArtCraft/FigCraft" / exe for v in ("ProgramW6432", "ProgramFiles") if os.environ.get(v)]
        spots += [Path("/Applications/FigCraft.app/Contents/MacOS") / exe, Path("/usr/local/bin") / exe, Path("/opt/homebrew/bin") / exe]
        if shutil.which(exe):
            spots.append(Path(shutil.which(exe)))
    return next((str(p.resolve()) for p in spots if p.is_file()), None)


def find_studio():
    if WIN:
        bat = Path(os.environ.get("LOCALAPPDATA", "")) / "Roblox/mcp.bat"
        return ("cmd.exe", ["/c", "%LOCALAPPDATA%\\Roblox\\mcp.bat"]) if bat.is_file() else None
    mac = Path("/Applications/RobloxStudio.app/Contents/MacOS/StudioMCP")
    return (str(mac), []) if mac.is_file() else None


def answers(cmd, args):
    """Starts the FigCraft server once and says hello, to prove it works before it is written down."""
    hello = {"jsonrpc": "2.0", "id": 1, "method": "initialize",
             "params": {"protocolVersion": "2024-11-05", "capabilities": {}, "clientInfo": {"name": "ro-team-kit", "version": "1"}}}
    try:
        p = subprocess.run([cmd, *args], input=json.dumps(hello) + "\n", capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=20)
    except (OSError, subprocess.TimeoutExpired) as e:
        return False, str(e)
    return '"serverInfo"' in p.stdout, (p.stderr or p.stdout).strip()[:300]


def json_file(rel, servers):
    p = ROOT / rel
    data = json.loads(p.read_text(encoding="utf-8") or "{}") if p.exists() else {}
    data.setdefault("mcpServers", {}).update({n: {"command": c, "args": a} for n, (c, a) in servers.items()})
    return p, json.dumps(data, indent=2) + "\n"


def toml_file(rel, servers):
    p = ROOT / rel
    text = p.read_text(encoding="utf-8") if p.exists() else ""
    for n, (c, a) in servers.items():
        # a table runs until the next line that starts with [ and a name
        text = re.sub(rf"(?ms)^\[mcp_servers\.{re.escape(n)}\]\n.*?(?=^\[\[?[\w\"]|\Z)", "", text)
        text = text.rstrip("\n") + ("\n\n" if text.strip() else "")
        text += f"[mcp_servers.{n}]\ncommand = {json.dumps(c)}\nargs = {json.dumps(a)}\n"
    return p, text


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--figcraft", metavar="PATH")
    opt = ap.parse_args()
    servers, missing = {}, 0

    studio = find_studio()
    if studio:
        servers["Roblox_Studio"] = studio
        print("OK       Roblox Studio's MCP server is on this computer")
    else:
        missing += 1
        print("MISSING  Roblox Studio's MCP server: install or update Roblox Studio and open it once")

    fig = find_figcraft(opt.figcraft)
    if fig:
        args = ["mcp", "--headless", "--automation-read-root", str(ROOT), "--automation-write-root", str(ROOT)]
        good, why = answers(fig, args)
        if good:
            servers["figcraft"] = (fig, args)
            print(f"OK       FigCraft answers ({fig}). It may only use files in this folder")
        else:
            missing += 1
            print(f"PROBLEM  FigCraft is there but didn't answer: {why}")
    else:
        missing += 1
        print("MISSING  FigCraft: https://github.com/storytold/figcraft/releases/latest (or give its place with --figcraft)")

    if servers:
        for p, text in (json_file(".mcp.json", servers), toml_file(".codex/config.toml", servers), json_file(".agents/mcp_config.json", servers)):
            rel = p.relative_to(ROOT).as_posix()
            if p.exists() and p.read_text(encoding="utf-8") == text:
                print(f"SAME     {rel}")
            elif opt.write:
                p.parent.mkdir(exist_ok=True)
                p.write_bytes(text.encode("utf-8"))
                print(f"WROTE    {rel}")
            else:
                print(f"\nWould write {rel}:\n{text}")
        print("\nNow start a new chat in this folder so your AI tool sees them." if opt.write else "\nNothing changed. Add --write to write it.")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
