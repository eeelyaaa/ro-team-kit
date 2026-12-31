---
description: "Turn an idea, sketch, mockup or icon file into an approved screen design, then into a working Roblox screen."
argument-hint: "<project> <idea, image path, or icon PDF>"
---

Run the GUI pipeline for: $ARGUMENTS

Where a step says to launch a role, launch it as a helper (or do its work yourself from `.claude/agents/<role>.md` if your tool can't launch helpers).

1. Confirm `projects/<project>/team/CLAUDE.md` exists; if not, run `/new-project` first.
2. Pick where to design. Use FigCraft if its MCP tools answer (setup: `vault/roblox-docs/figcraft-mcp.md`). Without it, use another design tool the manager has, or work from their sketch or picture. Say which one you are using.
3. For an icon PDF or image file, run `.venv/Scripts/python scripts/extract_icons.py <file>` (Mac: `.venv/bin/python ...`) (the top of the script says what it needs installed). Look at every contact sheet in `vault/work/<file-name>/` yourself. Hold back any icon with a watermark and tell the manager which and why. Never remove a watermark.
4. No `team/style-guide.md` yet? Launch the `art-director` role first to draft one for approval, unless the manager says to skip it.
5. Launch the `gui-designer` role to design the screen, following its playbook and the style guide. Show the manager a picture at phone and desktop size and wait for their approval.
6. After approval: export the art, upload the images the manager approved, and build the screen the way the game's `team/CLAUDE.md` says. Check it in Studio on the devices the brief names.
7. Report the design file's path, pictures of the built screen, icons held back, any `BLOCKED: manager` steps, and what is `UNVERIFIED`. Don't commit or push unless asked.
