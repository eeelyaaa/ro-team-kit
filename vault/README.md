# Vault

What the team knows about making Roblox games, shared by every game you build here. It starts with general guides, and gets better each time you write down what happened in your own game.

You don't have to do anything here to start: the agents read it for you. Come back when you have played your game and want the team to remember what you learned.

## Folders

| Folder | What it holds | Who writes it |
|---|---|---|
| `playbooks/` | One guide per role, read before that role works | Curator, with your approval |
| `patterns/` | Techniques worth reusing, one file each. `INDEX.md` is the list, made by `scripts/vault_index.py` | Curator |
| `roblox-docs/` | Short summaries of official Roblox pages, with links and the date checked | Any agent that looks something up |
| `reference/` | Longer guides: Blender to Roblox, animation, first-person hands | Curator, with your approval |
| `templates/` | Blank forms the agents copy | You |
| `inbox/` | Your drop zone: short text notes in `notes/`, screenshots and designs in `images/` | You and the agents |
| `observations/` | What happened, one file per test or lesson. Never edited afterwards | Curator, during `/retro` and `/curate` |
| `proposals/` | Suggested changes to the playbooks, waiting for your yes or no | Curator |
| `work/` | Output from scripts, such as extracted icons. Appears when needed | Scripts |

`curation-log.md` lists what has been processed.

## From a note to a playbook

```
your note or playtest -> observation -> pattern -> proposal -> you say yes -> playbook
```

1. **You notice something.** "Nobody found the shop button." Run `/retro <game>` after a playtest, or drop a text file in `inbox/notes/`. Agents write their own surprises in the game's `team/lessons.md`.
2. **It becomes an observation:** what was tried, what was expected, what happened, how sure we are.
3. **`/curate` finds the reusable part** and writes a pattern: what to do, why it works, when it fails.
4. **The curator proposes** adding it to a playbook, if there is enough evidence. You decide.
5. **Every later game uses it.** Patterns that aren't in a playbook are still offered by `/ideate` as optional ideas. They never replace what you asked for.

New evidence can also change or retire an old entry. Retired patterns stay, with the reason, so the team remembers what failed.

## How sure are we?

Every pattern and playbook entry says where it comes from. Strongest first:

| Level | Meaning | In the starter guides |
|---|---|---|
| `own-game` | Seen with real players in a published game of yours | "Seen in a live game" |
| `docs` | Stated in Roblox's official documentation | "Roblox docs" |
| `own-dev` | Tried or measured in Studio while building. Good for how the engine or a tool behaves; says nothing about what players like | "Tested in Studio" |
| `multi-source` | Three or more independent sources agree | "Common advice, not measured" |
| `unverified` | One or two sources, or a guess. Something to test, not a rule | "Common advice, not measured" |

The starter guides came with the kit, so "Seen in a live game" there means a game the kit's makers published. Results from your own game outrank it.

**A pattern may go into a playbook** when it is `own-game`, `docs`, `own-dev` (technical facts only) or `multi-source`, and you approve it. `unverified` ones wait.

Independent means the sources didn't get it from each other: three people repeating one video are one source. Even good advice often comes only from people who succeeded, so test it in your own game.

## Keeping it tidy

- Never edit or delete an observation. If one was wrong, add a new one that corrects it and links to it.
- Tag patterns with a genre (`obby`, `tycoon`, `simulator`, `horror`, `rpg`) and a topic (`onboarding`, `shop-ui`, `daily-rewards`, `juice`).
- Keep playbooks short. When one passes about 12 KB, open it with a table that says which section to read for which task.
- Record techniques, never copied assets, layouts or scripts.
- Run `python scripts/vault_index.py` after changing patterns. It rebuilds the list and names broken links.
- Roblox changes often. Check a summary in `roblox-docs/` again when it is more than about three months old.
