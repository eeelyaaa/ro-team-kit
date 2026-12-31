---
description: "Give a game its sound: list what needs one, find candidates, build a page for the manager to listen and pick, then upload, wire and check them."
argument-hint: "<project> [what: \"direction\", \"audit\", \"ui\", \"ambience for the lobby\", \"music\", a feature name, or nothing for the whole game]"
---

Run the audio pipeline for: $ARGUMENTS

Where a step says to launch a role, launch it as a helper (or do its work yourself from `.claude/agents/<role>.md` if your tool can't launch helpers).

1. Confirm `projects/<project>/team/CLAUDE.md` exists; if not, run `/new-project` first.
2. Run `bash scripts/doctor.sh` and read the "Audio" lines. If earshot is missing, say once what it would add, and carry on with the Creator Store. Don't install anything without a yes.
3. Launch the `audio-specialist` role with the scope. It follows the `roblox-audio` skill and its playbook:
   - no `team/sound-direction.md` yet: draft it first (families, sources, what stays silent, where music plays) for the manager's approval, unless they say to skip it;
   - write or update the sound map in `team/requirements/sound-map.md`;
   - find three candidates per new sound, measure each file, and put them in `team/audio/candidates/<slot>/` with a `candidates.json`;
   - build the listening page: `python scripts/listening_page.py projects/<project>/team/audio/candidates`.
4. Give the manager the page's path, the count (events, new sounds, reused, silent on purpose), any cost, and the questions. Wait for their picks. In a `/build` run, don't wait: the specialist picks by the measurements, marks it `team pick, UNVERIFIED by ear`, and the page goes on the playtest list.
5. After the picks, the specialist uploads what needs uploading, records ids in `team/assets.md`, and writes the wiring table. Launch the `scripter` role to wire it.
6. Check in Studio: every id loads, each sound plays once at its moment, nothing stacks, the console is clean.
7. Report what was added, what was checked and how, and what is `UNVERIFIED` until the manager listens in the game. Don't commit or push unless asked.
