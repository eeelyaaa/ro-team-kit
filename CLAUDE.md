@AGENTS.md

# Claude Code only

- Start Claude Code in this folder so the roles, commands and skills load.
- The main chat launches the roles and checks their work. Set `model` on every launch. An agent without one uses the main chat's model, which can be slow and expensive. Use a strong model where a mistake is costly or hard to see (saving, purchases, security, a bug two tries haven't fixed), a mid-size one for well-described work, a small one for lookups.
- After changing a role, a command or a skill, run `python scripts/sync_tools.py`. It updates the copies the other AI tools read.
