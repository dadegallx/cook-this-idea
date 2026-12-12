# Tasting

The build is reviewed and every test passes. That says the code does what the builder meant. It doesn't yet say the dish is what I asked for. Tasting is where you find out, before I do: the dish is used the way I'll use it, against each criterion my go locked. When that's done well, I come to the table to confirm, not to discover.

## Who tastes

Fresh eyes: a subagent that didn't build it. The builder tastes what it meant to make; a fresh taster tastes what's there. It gets what I'd have: the locked criteria, the checks the plan promised for them, and whatever the repo says about installing and running it. Not the briefs or the units' notes, which would tell it what was meant. If it can't get the thing running from what the repo says, that's its first finding.

## Each criterion, checked by an agent

The plan says how each criterion gets checked; the taster runs those checks on what the build handed back, through the same door I'd use: the real app, the real command, the launcher I'd open it from. A test stub or an internal shortcut only stands in when the plan said so, because the gap between the shortcut and the door is exactly where a working build still fails me.

Evidence is the thing itself, not a claim about it:

- **Something on a screen:** a screenshot, before and after when something changes, a few seconds of recording when it moves.
- **Something in a terminal:** the command and its real output, as it came.
- **A number:** the measurement beside its bar. "0.41 s, median of 5 (needs under 1 s)."
- **A skill or a prompt:** most of its tasting happened in the evals while we worked it out (`for-an-agent.md`), so there may be little left. But when it sits inside something that has to work as a whole, an app people already use, taste the whole thing through its door like any other dish.

Each piece says in a line how it was checked: "clicked Export in the app, then opened the file: three rows and a total line". That line is how I tell a real check from a hopeful one. Where there's a true answer, a check scores it, so nobody is counting by eye.

The taster also reports what no criterion covers but a user would trip on: something slow, ugly or odd on the way. It reports these and fixes nothing.

Before any of it reaches me, look at each piece yourself: does it show what its row claims? The taster read what's there; you know what I asked for.

## When a criterion fails

A fail goes back to the build like any gap: a failing test first, the fix on the same pull request, then that criterion tasted again, with any other it could have touched. That way what I'm handed is still exactly what was tasted. Two things come to me instead. Passing would mean changing a criterion or something I chose. Or the same criterion fails a second time, which usually means the plan cut it wrong. Never soften a criterion to make it pass: the go locked them, and changing one is mine.

## What needs my hands

Some things only a person can do or judge, and they come in two kinds that belong in different places.

- **An unlock**: a permission, a consent prompt, a second screen plugged in, a sign-in. It isn't a check, it's what lets an agent check. These are asked for first, before the go (`plan.md`), so the tasting runs while I'm away. If one turns up anyway, taste everything it doesn't block, then ask me for it in one line.
- **A human check**: a criterion only a person can judge, marked as mine since the destination. It comes last, after everything an agent could check.

## What you show me

Write it as `tasting.md` in the work folder, with its evidence files beside it, each shown as a picture (`![what it shows](file)`). It joins the page under the plan, so each piece of evidence sits beside the criterion it answers, and the render script carries the pictures and clips inside the page.

- **At the top, one line:** how many criteria pass, then anything that failed, surprised the taster, or that you doubt. If all is well, the line says so.
- **Then a row per criterion**, in the plan's order: pass or fail, the evidence itself (on the page, not behind a link), how it was checked, and the one thing I'd do to try it myself in ten seconds.
- **Last, marked as mine:** the human checks, numbered, each with what I should see.

In chat, the top line, my steps and the link. On the tracker, the same as a comment on the build's issue, which moves to "with me".

## Accepted

I taste it with the page open. It's accepted when I say so. If I find something the tasting didn't, it's a fail like any other, and a steer for the look-back.

Once I've said yes, move the build to done. Merging is mine.
