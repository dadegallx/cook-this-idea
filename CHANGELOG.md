# Changelog

Every change that reaches people who use cook-this-idea is listed here, newest first.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the
version numbers follow [Semantic Versioning](https://semver.org/spec/v2.0.0.html):
a fix bumps the last number, something new bumps the middle one.

## [Unreleased]

## [0.2.1] - 2026-12-29

### Changed
- The install steps now start with Claude.ai, which makes the skill available in cloud
  sessions too, and say plainly which steps only cover one computer.

### Fixed
- The old desktop app steps could install the skill on that computer only, so it never
  showed up in cloud sessions.

## [0.2.0] - 2026-12-21

### Added
- In a Claude project, the project chat becomes the chef and starts a thread for each
  piece. How to work there is in `references/in-a-project.md`.
- You can start a job in plain words ("cook this idea: …") as well as with
  `/cook-this-idea`, since a slash command in a project lands in a thread.
- This changelog, and a git tag and GitHub release for every version.

### Changed
- What depends on where the skill runs now lives in one file per setting,
  `references/in-a-terminal.md` and `references/in-a-project.md`; the rest of the skill
  says what to do, not where.
- Which hat a session wears (chef or piece) depends on its role, not on how the job
  was started.
- How a skill should be written moves from `references/for-an-agent.md` to its own
  file, `references/a-good-skill.md`.
- The README credits wayfinder, office hours and Compound Engineering.

### Fixed
- The plugin has a version again. 0.1.1 dropped it by mistake.

## [0.1.1] - 2026-12-14

### Added
- Install steps for `npx skills add`, the Claude desktop app (with screenshots) and
  other agents.

### Removed
- The version in `plugin.json`, by mistake. Put back in 0.2.0.

## [0.1.0] - 2026-12-12

### Added
- The cook-this-idea skill, packaged as a Claude Code plugin with its own marketplace,
  under the MIT licence, with a README that walks through a job, start to finish.

[Unreleased]: https://github.com/dadegallx/cook-this-idea/compare/v0.2.1...HEAD
[0.2.1]: https://github.com/dadegallx/cook-this-idea/compare/v0.2.0...v0.2.1
[0.2.0]: https://github.com/dadegallx/cook-this-idea/compare/v0.1.1...v0.2.0
[0.1.1]: https://github.com/dadegallx/cook-this-idea/compare/v0.1.0...v0.1.1
[0.1.0]: https://github.com/dadegallx/cook-this-idea/releases/tag/v0.1.0
