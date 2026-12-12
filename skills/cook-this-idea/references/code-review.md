# Code review

You wrote the code, so you read what you meant; a fresh reader reads what's there. The review is the last step of the build, and the last chance to catch a mistake before it costs my attention at the tasting.

## Two readers, two questions

Give the diff from main to the build's branch to two fresh subagents at the same time, one question each. Code can pass one and fail the other, and a single reader lets the one it passes hide the one it fails.

- **Does it match the plan?** Read against the spec and the plan: what was asked for and is missing or half done, what looks done but does the wrong thing, and what was built that nobody asked for. That last one matters most to me, because it's a choice made for me that I never saw.
- **Is it built well?** Read against the repo's own rules, if it has any, then against a tidy kitchen: deep modules with small surfaces, names that say what things are, no logic copied from one place to another, nothing built for a need we don't have, tests that check what a user would notice.

Each finding quotes the line it's about. A finding that can't is a hunch, and you drop it.

## Acting on it

- **A clear fix**, one any good engineer would just make: make it, with a failing test first if it's a bug, and run every test again.
- **Anything that changes what I chose**: stop and come to me, with the finding and your suggestion.
- **Anything you disagree with**: leave it, with a line on why.

One pass. A review finds something new every time it runs, so running it until it comes back clean never ends. Fix what it found, check the tests, and stop.

## What you hand back

A few lines, as a comment on the build's issue: what the review found, what you fixed, and what you left and why.
