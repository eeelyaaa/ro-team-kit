# Avatar models from a user id (statues, champions)

Checked: 2026-12-29

From create.roblox.com and the DevForum. Check again after February 2027 (joint rollout below).

- `Players:CreateHumanoidModelFromUserIdAsync(userId)` is the current call. It yields and raises on failure: run it in its own
  task inside a pcall, keep the old model until the new one is ready, and have something to show while it loads.
- **Joints are changing.** With `StarterPlayer.AvatarJointUpgrade`, `Motor6D` joints become `AnimationConstraint` plus
  `BallSocketConstraint`, and accessories hang on `AccessoryRigidConstraint`. The rollout is planned for February 2027 (sources give
  the 8th and the 18th). Code that looks only for `Motor6D` finds nothing on an upgraded model.
- `AnimationConstraint.Transform` is not saved and not a lasting pose. For a still statue, move the parts to the pose and anchor them:
  that works with both kinds of joints.
- A badge for the winner: `badgeservice-awarding.md`.

Sources:
- https://create.roblox.com/docs/reference/engine/classes/Players
- https://create.roblox.com/docs/reference/engine/classes/AnimationConstraint
- https://devforum.roblox.com/t/avatar-joint-upgrade-aju-phase-2-rollout-updated-migration-recommendations/4656414
- https://devforum.roblox.com/t/how-to-work-with-animationconstraints-or-revert-back-to-motor6ds-avatarjointupgrade/5020380
