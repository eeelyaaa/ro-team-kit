# Start prompt for <Game name>

First: `approval.md` must say `Status: APPROVED`. If it doesn't, reply **approve** (or what to change) in the pitch chat.

Before you paste, do the "before the build starts" steps in `build-plan.md`:
- [ ] ...

Then start a new chat in the kit's main folder and paste the line below.

```
/build <slug>
```

In Codex it is `$build <slug>`. If your tool knows neither, paste this instead: `Read .claude/commands/build.md and follow it for <slug>.`

To stop at a milestone instead of running to the end, add it: `/build <slug> until M1`.
After a usage limit or a closed chat, the same line in a new chat picks up where the build stopped.
