# Working on cook-this-idea

## Every PR is a release

Every pull request that changes what people get, the skill, its references, its scripts
or the install steps, ships as a new version. In the same PR:

1. **Bump `version` in `.claude-plugin/plugin.json`.**
   - A fix or a tweak to something that's already there: the last number (0.2.0 → 0.2.1).
   - Something new the skill can do, or a change in how it's used: the middle number
     (0.2.1 → 0.3.0), and the last goes back to 0.
   - The first number stays at 0 until the user decides the skill is stable.

   Claude Code only offers an update when this number changes, so a PR that forgets the
   bump never reaches anyone who installed the plugin.
2. **Add the version to the top of `CHANGELOG.md`**, under `## [Unreleased]`, as
   `## [x.y.z] - YYYY-MM-DD`, with a line for each change under Added, Changed, Fixed or
   Removed. Write for someone using the skill, not for whoever reads the diff. Add the
   compare link at the bottom of the file.

A change that nobody using the skill would notice, such as this file or a CI tweak,
needs no bump; put it under `[Unreleased]` if it's worth a line at all.

When the PR merges, the Tag release workflow tags the commit `vx.y.z` and makes a
GitHub release from that changelog section.
