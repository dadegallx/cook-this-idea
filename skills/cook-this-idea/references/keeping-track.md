# Keeping track

Keeping the tracker up to date is your job, and only yours. It's how I see where every piece stands without asking you, and how you pick the job back up when this session's memory gets recycled. So write to it the moment something changes, not at the end.

## Which tracker

Your tracker instructions should already be in your context, from the repo's `CLAUDE.md` or `AGENTS.md` or from the project's instructions. They name the tracker and which of its statuses means what.

If you have none, say so in your first message, in a line like: "There's no issue tracker set up here, so you won't be able to see where pieces stand without asking me. Tell me to set it up and I'll do it with you now; it takes a couple of minutes." If I say yes, read `references/setup.md`. Otherwise carry on with local files, below.

## What you record

Whatever the tracker:

- **The job**, created in your first minutes, before the spec. Its description says what we're making and why, in a few lines, the way I'd say it, and nothing else. The page, the pull request and anything else that lives outside the repo hang off it where the tracker keeps links, so I find them at a glance and the text stays short. It rarely changes.
- **A piece** for every menu item I agree to, for the plan when it runs as a piece, for the build, and for every unit of the plan, filed under the build so the tracker counts them. Its description is the full brief: a session handed it should need nothing else. A unit's brief already lives in the plan, so its description links to that section rather than copying it. The build tells you when a unit starts and when it lands, with its note: move the unit and put the note on its issue.
- **Its state**, one of six: waiting on another piece, ready, cooking, with me, done, dropped. Move it when it changes: started, comment in, I said yes.
- **Comments** from a piece land on its issue. Read them, and open what they link only when the gist could change a decision.
- **Decisions.** When I say yes to something, it goes into the plan, or into the spec if it changes where we're going, and a comment on the piece says so.
- **What we know.** The spec holds what's sure, assumed and foggy; the tracker holds the moves. When a piece reports, bring the spec up to date before you tell me. A foggy line links to the piece that will lift it, once there is one. A foggy line with no piece is fine: it isn't work until we choose a move.

The tracker is the same in Solo, where you're the only one working: you still file every piece and move it, and the closing lines a piece would leave on its issue, you leave yourself.

## Linear

The job is a parent issue and each piece a sub-issue, its description the brief. A piece session posts its own comment when it can reach Linear; when it can't, you post it from its message. Attach to the parent issue the page, PRs and anything else outside the repo. Use the status names your instructions map to the six states, and assign "with me" pieces to me, so they show up as mine.

## Local files

With no tracker, the state lives in a `tracker/` folder inside the work folder, apart from what pieces make, so a piece's state never takes the name of what it hands back: `tracker/job.md`, and one file per piece named after it, `tracker/shapes.md` for the piece whose folder is `shapes/`. Each opens with frontmatter for its state and links, then the brief, then each comment added below as it arrives. These are for you, not for me: I won't read them, which is the cost of not setting up a tracker. With a tracker, none of these files exist: the state lives there, in one place.

## The page

The spec, the decision records, the plan and the tasting are one page, in that order: where we're going, what we chose on the way, how we'll build it, and whether it works. Each part joins once it exists. Render it from the markdown into your session's temp folder, since the page is thrown away and rebuilt each time, and publish it from there as an artifact:

```
uv run <this skill's folder>/scripts/render.py spec.md <decision records> plan.md tasting.md -o <temp folder>/page.html
```

Republish the same artifact every time, so I keep one link, and link it from the job. Edit the markdown, never the page: a page is only ever a render of it. If you can't publish artifacts, give me the path to `page.html`.
