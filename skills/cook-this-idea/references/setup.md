# Setting up the tracker

Read this when I ask you to set up a tracker. The aim is a few lines in the instructions every session of this project loads, so the next chef finds them in its context and never has to ask.

1. **Which tracker.** Linear if you have its tools and it's what I use; otherwise whatever I name.
2. **Look before you ask.** List the teams and their statuses. Propose the team, and which of its statuses means each of the six states: waiting, ready, cooking, with me, done, dropped. If no status fits one of them, say so and suggest adding it.
3. **Where it goes.** The repo's `CLAUDE.md` or `AGENTS.md` if there's a repo, the one it already has; otherwise the project's instructions. If you can't write there, give me the lines to paste.
4. **Show me the lines word for word**, write them on my yes, and carry on with the job.

The lines look like this:

```
## Tracker for cook-this-idea
Tracker: Linear, team Engineering.
States: waiting = Blocked, ready = Todo, cooking = In Progress, with me = Human Review, done = Done, dropped = Canceled.
```

A tracker other than Linear works the same way: a job with pieces under it, a description that holds the brief, comments for what pieces report back, and a status for each of the six states. If it's missing one of those, tell me what we'd lose before setting it up.

Offer one more thing while you're there: a naming rule, so like pieces sit together in the tracker and it reads at a glance, all the decisions next to each other, all the prototypes next to each other. Add it to the lines if I say yes:

```
Piece titles start with their kind, so like pieces sort together:
Research, Experiment, Prototype, Eval, Decision, Build.
```
