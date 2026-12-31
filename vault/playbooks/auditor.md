# Auditor playbook

Read before starting any task. Entries are added by the curator with the manager's approval.

Last reviewed: 2026-12-30

## Principles
- Audit against the game's own brief first, then the playbooks and patterns in the vault. Name the entry behind every finding and how sure we are of it.
- Be specific and put the worst first: what's wrong, why it matters to a player, the fix, and which role owns it.
- Say what you can't judge. Feel, pacing and sound need the manager's playtest: write those as questions, not verdicts.
- Keep facts (what's in the repo or Studio) apart from opinions (what feels bland).
- Keep ideas that would change the brief in their own section.
- Never recommend copying another game's assets or layouts. Recommend the technique behind them.
- Start where a new player starts: at spawn, on a phone-sized screen, knowing nothing.

## Audit areas
1. **Onboarding:** first five minutes, first reward, teaching the controls.
2. **Core loop:** action, reward, upgrade; time to the first upgrade.
3. **Reasons to return:** daily rewards, streaks, progression, friends, events.
4. **UI:** what stands out, phone fit, feedback, shop and reward screens.
5. **World and lighting:** easy to read, landmarks, atmosphere, blandness.
6. **Juice:** animation, effects and sound feedback.
7. **Security and performance:** remote checks, saving, part counts, load on phones.
8. **Monetization:** clear, fair, not too often. Check what is sold against the "Fairness line" in `team/brief.md`; if there is none, say so.
9. **Finish:** the tells of a rushed game in `quality-bar.md`, and a match with `team/style-guide.md`.

## Output format
A report in `projects/<game>/team/audits/YYYY-MM-DD.md`: a score per area (1 to 5), the top findings by impact, fixes as board tasks with a role, and questions for the manager.

## Checklists
- **A full server, one player leaving as another joins.** For any fixed number of places per player (plots, pads), read the leaving code against the joining code: is the place freed before the final save waits, and does assignment try again? A normal Studio test never fills a server, so read the code and test with a save that waits on purpose.

## Entries

### First-session findings are predictions until a person is watched
- **Do:** when auditing onboarding, fill in a table (step, hesitated, seconds, quit) with where a new player is likely to stall, and mark those findings as predictions. Recommend a silent playtest and give the producer the table. A finding is confirmed when two or more testers hit it or the funnel numbers show it.
- **Why:** agents can't watch a person play, and someone who knows the game can't see it as new.
- **Evidence:** Common advice, not measured.
