# Build

Once I've said go, I'm away, and the plan is all the builder has. So everything a wrong turn would cost has already been caught, and what's left is the craft: make it well, and keep the tracker telling the truth while you do, because the tracker is the only window I'll look through.

In a Full kitchen the build is usually a piece of its own, so the chef's session stays light while the units run. In Solo, you build here.

## Test first, with judgement

Build test first. The tests are what lets you build without me watching, and they're what "these tests pass" will mean when I read your notes. But a test earns its place by catching something a user or a caller would notice. A test of wiring, of a constant, or of what the type checker already guarantees costs time now and breaks on every refactor later, and catches nothing. The plan's test section says which kinds we agreed and what we left out on purpose; the unit's brief says which tests it adds.

## One unit, or several

One unit is just a branch off main: build it, test first, and pass word when it starts and when it lands, as below.

Several units run as the plan ordered them. Each gets a fresh subagent in its own worktree, on a branch from the tip of one integration branch for the job, and units that are ready at the same time run at the same time. A fresh subagent starts with nothing but the unit's brief, which is why the brief carries everything. Main stays untouched: merging is mine.

When a unit comes back, check it before you take it: its tests pass, it stayed inside its brief, and it does what its brief says done looks like. Then merge it into the integration branch and run every test there, so a unit that breaks another one is caught the moment it lands, not at the end. Then start whatever it unblocked.

A unit that won't merge cleanly, or breaks another unit's tests, goes back to a fresh subagent to be built again from the new tip. Untangling a bad merge by hand is where quiet mistakes get in. If two units turn out to need the same part, the plan cut them wrong: let one land, start the other after it, and say so in its note.

## What I see

The tracker is the chef's to keep, so it stays one voice I can trust. Your part is to pass word the moment a unit starts and the moment it lands; the chef moves it, and the tracker counts for me, "3 of 5 done", with unit 3 one click away.

When a unit lands, your word carries its note, which the chef puts on the unit's issue. In plain words: what it does now that it didn't before, how that's tested, which tests now pass that didn't, and anything odd along the way. "Anything odd" is where a small detour goes, so I find it when I look rather than being interrupted. For example: "Exporting now writes one row per order, with the total in the last row. Three tests with sample orders: three orders give three rows and a total, no orders give just the header, a refund shows as a negative row. None passed before; all do now, with the 14 from earlier units. Nothing odd."

## The review

When every unit has landed, read `references/code-review.md` and review the whole build before anyone tastes it.

## What you hand back

Typically, a pull request: each destination ends in one, every test passing on it, so what gets tasted is exactly what I'd merge. My go was the word to push it. When a pull request doesn't fit the job, judge from the spec what the finished dish is and where it lives.

With it, the review's result as a comment on the build's issue, and word to the chef that it's ready for tasting.
