![ro-team-kit: AI agents that help you make Roblox games](docs/banner.png)

# ro-team-kit

**A team of AI agents that helps you make Roblox games.** You bring the idea and an AI subscription. The team plans, designs, codes, builds and checks the game with you, inside Roblox Studio.

Made for **Claude Code**, **Codex (ChatGPT)** and **Antigravity (Gemini)**. So far it has been used in Claude Code only. The setup for the other two follows their official guides and hasn't been tried yet. It is a folder of plain text guides, so other AI coding tools that read `AGENTS.md` can use it too.

Free and open source (MIT).

## What it does, and what you do

| The team | You |
|---|---|
| Turns your idea into a plan, a map and screens you can look at | Have the idea, and say yes or no |
| Writes the code and builds the world in Studio | Keep Studio open, and answer questions |
| Tests what it made and fixes mistakes | Play it. Only you can tell if it's fun or sounds good |
| Prepares the icon, title and description | Publish. The team never publishes, spends Robux or signs in for you |

This is not a one-click game maker. Expect to play, give feedback and fix things together. A full build uses a lot of your AI plan, so you may hit its limit and have to continue later. The team writes down where it stopped, so you can.

## Meet the team

Each agent is an AI helper with one job and its own guide. Why not one AI for everything? A helper with one job reads the right guide, checks the right things, and doesn't forget the menus because it was busy with the code.

**Plan**

| Agent | What it gets done | Why it matters |
|---|---|---|
| Producer | Splits your idea into small tasks and picks who does what | Big requests go wrong when they're done in one go |
| Game designer | What the player does, earns and comes back for | A game that works can still be boring |
| Tech lead | Sets up the project so it stays tidy | Messy projects get harder to change every week |

**Build**

| Agent | What it gets done | Why it matters |
|---|---|---|
| Scripter | The game code | Everything that happens in the game |
| Data engineer | Saving players' progress | Lost saves lose players |
| Builder | The map | Where to go should be clear without a sign |
| 3D modeler | Your own models, in Blender | Free models make games look alike |

**Look, feel and sound**

| Agent | What it gets done | Why it matters |
|---|---|---|
| Art director | One style for the whole game | Mixed styles look unfinished |
| GUI designer | Menus, shop, on-screen buttons | Many players are on a phone |
| Lighting specialist | Light and mood | The cheapest way to make a map look good |
| Animator and effects | Motion, particles, impact | Pressing a button should feel like something |
| Audio specialist | Sounds and music | Silent games feel broken |
| View critic | Checks the camera at every step | If you can't see it, you can't play it |

**Check and release**

| Agent | What it gets done | Why it matters |
|---|---|---|
| Exploit reviewer | Looks for ways to cheat | Cheaters ruin a game for everyone |
| Performance optimizer | Finds lag, mainly on phones | Players leave a game that stutters |
| Auditor | Reviews the whole game and lists what to fix | Fresh eyes catch what the builders missed |
| Live ops | Game page, launch and updates | Nobody plays a game they never click on |
| Curator | Turns what you learned into better guides | Your second game starts smarter than your first |

## Install

You do three things, and your AI does the rest.

### 1. Get Roblox Studio and one AI tool
- **[Roblox Studio](https://create.roblox.com/)**, up to date.
- **One AI tool.** Each has a desktop app, which is easiest if you're new. Or use the terminal, the window where you type commands (close and reopen it after installing). Check the tool's age limit first: Claude, for example, is for 18 and over.

| You have | App and guide | Terminal, Windows (PowerShell) | Terminal, Mac | Start it with |
|---|---|---|---|---|
| Claude (Pro or higher) | [Claude](https://code.claude.com/docs/en/desktop) | `irm https://claude.ai/install.ps1 \| iex` | `curl -fsSL https://claude.ai/install.sh \| bash` | `claude` |
| ChatGPT (Plus or higher) | [Codex](https://learn.chatgpt.com/docs/codex/cli) | `irm https://chatgpt.com/codex/install.ps1 \| iex` | `curl -fsSL https://chatgpt.com/codex/install.sh \| sh` | `codex` |
| Gemini | [Antigravity](https://antigravity.google/docs/getting-started/) | `irm https://antigravity.google/cli/install.ps1 \| iex` | `curl -fsSL https://antigravity.google/cli/install.sh \| bash` | `agy` |

What each plan includes changes, so check the linked page. (Commands checked 2026-12-30.)

### 2. Get the kit
On this page, press **Code**, then **Download ZIP**. Unzip it (Windows: right-click the file, **Extract All**) and put the folder where you want to keep it. Already use Git? `git clone` works too.

### 3. Open the kit's folder in your AI tool and type

The right folder is the one with `README.md` in it. In the Claude app, open the **Code** tab and choose that folder.

```
/setup-ro-team
```

In Codex it is `$setup-ro-team`. In any tool you can also say: "Follow `.claude/commands/setup-ro-team.md`."

It checks what's missing, asks before it installs anything, connects Roblox Studio and FigCraft for this folder, and tests that it works. It also tells you the few clicks only you can do, such as the switch inside Studio. At the end it asks you to start a new chat and type the same command once more, so it can test everything.

### What it sets up
| Tool | For | Needed? |
|---|---|---|
| [Git](https://git-scm.com/downloads) | Saving steps you can go back to | Yes |
| [Python](https://www.python.org/downloads/) 3.9 or newer | The team's helper scripts | Yes |
| Studio's MCP server | MCP is how an AI connects to an app: the cable between your AI and Roblox Studio | Yes |
| [FigCraft](https://github.com/storytold/figcraft), a free design app | Drawing the map and menus, so you can say yes or no before anything is built | Recommended. Without it you get simple sketches |
| [Blender](https://www.blender.org/download/) | Your own 3D models | Only if you want them |
| An image generator you already pay for | Concept art and icons. The team tells you the cost and asks first | No |

### What your AI may do in Studio
Click **MCP** at the bottom right of Studio, then **MCP Permissions**. You choose per game, and **Balanced** is a good start. Turn on more only when a task needs it, and turn it off again after. Some permissions can spend Robux or change a live game. ([Roblox's guide](https://create.roblox.com/docs/studio/mcp-open-cloud), checked 2026-12-31)

**Testing saves** needs two switches, on a test game only: **File > Experience Settings > Security > Enable Studio Access to API Services**, and in MCP Permissions, under **Save & load data**, reading and updating data stores.

<details>
<summary>Prefer to set it up by hand?</summary>

1. Install Git, Python (on Windows, tick "Add to PATH") and FigCraft from the links above. FigCraft on Windows: the [file](https://github.com/storytold/figcraft/releases/latest) ending in `windows-x64.msi`. On a Mac: the `.dmg` and the `figcraft-cli` zip, unzipped into a folder that stays.
2. In Studio, open **Assistant**, press **…**, then **Manage MCP Servers**, and turn on **Enable Studio as MCP server**.
3. In the kit's folder, run `bash scripts/doctor.sh` to see what's missing.
4. Run `python scripts/connect_tools.py` to see the connection settings, and again with `--write` to save them. On a Mac, type `python3`, and add `--figcraft` with the folder of the unzipped `figcraft-cli`.
5. Start a new chat in the folder and ask: "Can you see my open Studio and your FigCraft tools?"

</details>

## Make your first game

Keep the first one small: one thing the player does over and over, and a reason to do it again.

1. **Pitch it.** The team asks a few questions, then shows you a plan, a map and the screens. Change what you don't like.
2. **Approve it, then build it.** The team works through the plan and gives you a game to play.
3. **Play it**, and say what's wrong in your own words.

| | Claude Code and Antigravity | Codex |
|---|---|---|
| Pitch | `/pitch sword-stand a tycoon where you forge and sell swords` | `$pitch sword-stand a tycoon where you forge and sell swords` |
| Build | `/build sword-stand` | `$build sword-stand` |
| Hit your plan's limit? | The same `/build` line in a new chat goes on where it stopped | The same `$build` line |

In any tool you can also just say it: "Follow `.claude/commands/pitch.md` for this idea: ...".

Already have a game? Use `new-project` to add it, then ask for what you want: "Add a daily reward."

## All commands

| Command | What it does |
|---|---|
| `setup-ro-team` | Installs and connects what the kit needs, and tests it |
| `pitch` | Turns an idea into a plan you approve |
| `build` | Builds the game from that plan |
| `new-project` | Adds a game you already have |
| `ideate` | Gives you options for a feature or a problem |
| `gui` | Designs a menu and puts it in the game |
| `audio` | Finds or makes sounds and lets you pick |
| `audit` | Reviews your game and lists what to fix |
| `retro` | Writes down what a playtest taught you |
| `curate` | Turns those lessons into better guides. You approve every change |
| `locks` | Shows which agent is using Studio, when several work at once |

## What's in the folder

| Folder | What it is |
|---|---|
| `AGENTS.md` | The team's rules. Read this to see how it thinks, and change it to suit you |
| `.claude/agents/`, `.claude/commands/` | The agents and the commands |
| `.agents/skills/` | Roblox know-how: saving, security, networking, speed, sound, 2D |
| `vault/` | The guides, short notes on Roblox's documentation, and the lessons you add |
| `pitches/`, `projects/` | Your plans and your games. Git ignores your games here, so each can have its own private repository |
| `scripts/` | Small helper tools |

## Good to know

- **Your AI tool can read and change any place you can open in Studio, not only the one that's open.** Save first, and try it in a test place before a game you care about.
- **Never paste passwords, keys or your Roblox cookie** into a chat or a file here.
- **Roblox changes often.** Each note says when it was checked. If something looks outdated, tell the team to check the official page.
- **The kit is free.** If it helped you, there's a [T-shirt with the robots on it](https://www.roblox.com/catalog/90343888473950/Ro-Team-Robot-Crew). That's the tip jar.
- **Read `CREDITS.md`** for the work this builds on.
- Not made by or connected to Roblox, Anthropic, OpenAI or Google.
