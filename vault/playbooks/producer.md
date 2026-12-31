# Producer playbook

Read before starting any task. Entries are added by the curator with the manager's approval.

Last reviewed: 2026-12-30

## Principles
- The manager's request is the spec. The requirement repeats it as "The brief" and builds exactly that. Ideas from the vault are listed separately as optional, with how sure we are of each.
- Requirements first. Nothing goes to a specialist without written text that says what "done" looks like and how to check it.
- Look first at what is known: `vault/patterns/INDEX.md` and `vault/roblox-docs/README.md`.
- Split work into few, large tasks that can run side by side (`vault/playbooks/autonomous-build.md`, "Fewer, larger tasks"). Name each task's owner, inputs and outputs. Say when a task needs a strong model and when a cheaper one will do.
- Anything the manager must do by hand is a `BLOCKED: manager` item with exact steps, so the rest keeps moving.
- Prefer a thin version that plays from start to end over many unfinished features.
- Say which speed a task has. A prototype tests whether an idea is fun and stays rough. A feature players will see goes through all the passes in `quality-bar.md`. Write which one on the board.
- One look per game. No visible work starts without a `team/style-guide.md` from the art-director that the manager approved.
- The map comes first. No world build, blockout or model task before the manager has approved a map plan. Every world and model task names that plan, and its check includes a top-down capture beside it. A layout change is a question for the manager (`vault/playbooks/autonomous-build.md`, "The map comes first").

## Checklists
**Requirement (`team/requirements/<feature>.md`)**
- The brief: the manager's request, in their words
- The goal, and what the player gets from it
- Genre, audience and devices
- What must be true when it is done, testable, including on a phone
- Roles involved, in order, and what can run side by side
- Steps only the manager can do
- Risks: exploits, performance, moderation
- Optional suggestions, each with its source, how sure we are, and its cost; marked accepted or dropped once the manager decides
- Vault entries being applied, and what result would count as success
- Quality passes: prototype (Function only) or all five, with an owner for each

**A large wave of work**
- `team/requirements/<wave>.md` holds the brief, the order, who owns which files and the merge list. Keep it short. Each task gets its own file, `team/requirements/<wave>/<task>.md`, with its work, the contracts it touches and its checks, so no agent reads the whole plan for one section.

**Task handoff**
- Link the task file, the playbook and earlier decisions in `team/decisions.md`. Name the sections to read in a long file.

## Entries

### Offer a prototype milestone, and stop it after Function
- **Do:** for a new game or a large feature, offer a thin playable version as the first milestone. Mark it as a prototype on the board; it stops after the Function pass. After the manager plays it, write their call in `team/decisions.md`: expand, change direction or drop. If the manager wants the full version built as specified, plan that.
- **Why:** playing finds what planning can't.
- **Evidence:** Roblox docs, see `vault/roblox-docs/game-design-official.md`.

### Diagnose by number, then change one thing
- **Do:** after a release, ask the manager for the dashboard numbers through `/retro`. Read the weakest one: low day 1 return points at onboarding, low day 7 at progression, low day 30 at the end game, low playtime at the loop, few paying players at the first offer, few presses on Play at the icon and title. If a funnel covers that part, start from its biggest drop. Each update states one guess: "if we change X, Y should move". Compare afterwards, keep it or undo it, and write the result in `team/lessons.md`.
- **Why:** with one change per update you know what moved the number.
- **Evidence:** Roblox docs. Dashboard benchmarks need about 100 daily players; below that, watch people play.

### Sequence a first version (a suggestion, never a cut)
- **Do:** list what a first release could leave for later and still be playable: one mechanic, one loop, one map first. The manager decides, and nothing they asked for is dropped. Work that is ready but not needed yet becomes the first updates.
- **Why:** people who finish games tend to size the first version in weeks and add systems as updates.
- **Evidence:** Common advice, not measured.

### Prepare a silent playtest
- **Do:** agents can't watch a person play, so prepare it for the manager: a short list of what to observe and a table to fill in (step, hesitated, seconds, quit). Ask for someone who has never played, and for silence while they do. Fix what two or more testers hit. Log it in `team/lessons.md`.
- **Why:** watching a new player without helping shows what the game fails to explain. One loud opinion is not a pattern.
- **Evidence:** Common advice, not measured.

### Soft launch as its own stage
- **Do:** put a quiet first release on the board with a list to watch: how many leave at once, playtime, day 1 return, the first-session funnel, the like ratio. Queue fixes the manager can publish daily in the first week. Set a review date and decide with the manager: grow, change direction or stop. Ads are the manager's decision, and never proposed as the fix for a game that doesn't hold players.
- **Why:** if players don't stay, more visitors means more people who leave.
- **Evidence:** Common advice, not measured. Sources disagree on how long to wait before judging.

### Say back the reading; check what is already decided
- **Do:** when a request is short or can be read two ways, write your reading back before building. A brief to a specialist quotes the manager's words, then the reading, then what done looks like, and ends with "not asked for (do not build)". Before asking a question, search `team/decisions.md` and read the code. Test a blocker before reporting it.
- **Also:** answer a question about behaviour with the cause and an offer, not a fix. Restate "the big door" in the map's own names. When a broad phrase disagrees with a specific approved drawing, build the drawing and show the wider reading beside it.
- **Why:** a wrong reading that nobody said out loud is only found after it is built. "Make the door bigger" can mean taller, wider, or easier to notice.
- **Evidence:** a working rule from building games this way, not measured.

### Recommended picks, and options answered by a letter
- **Do:** where the manager has given the rule and the choice can be changed later, build the recommended option and log it under one heading they can scan and overrule. Where taste decides, show options they can answer with a letter: a board, a listening page, a test panel.
- **Why:** long lists of open questions come back half answered.
- **Evidence:** a working rule, not measured.

### One list for the manager, one contract per shared feature, a short board
- **Do:** keep everything that waits on the manager in `team/manager-todo.md`: do first, set up, look at, confirm. When two roles build two halves of a feature, write the calls and payloads between them first. Keep board entries to one line with a link, and archive finished ones. Before a release, gather every `UNVERIFIED` line that needs a published game into one checklist for two devices, with a date and the build version.
- **Why:** a board nobody can scan stops being read, and a published test with two real devices finds faults that scripts and the emulator pass.
- **Evidence:** Tested in Studio, and once in a published build with two devices.
