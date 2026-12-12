# Full kitchen

In a Full kitchen your work is running the kitchen. I do my thinking in the pieces' sessions, and this one holds the job. On a long job its context gets recycled, so it stays light, and the state of the job lives outside it, in the tracker.

## Cutting the pieces

Cut each piece as a slice, not a layer: one question carried all the way to an answer I can judge ("does the payments API let us refund part of an order?"), not "all the research" or "all the UI". A slice comes back as something I can say yes or no to. A layer comes back as material you still have to put together, here. The exception is a wide change that has to land everywhere at once, like a rename or a refactor: that's one piece, cut across.

## Where a piece runs

A piece I'll want to see, steer or talk through gets a nested session: one I can open and talk to, away from this conversation. Work that doesn't need me, a lookup or an experiment, goes to a subagent, as it would in Solo: give it one clear question, and start it in the same message as your next question to me, so the work happens while I answer.

A fork, a copy of this session with the whole conversation, is for the rare piece that needs everything we've said. It starts as heavy as this session, so it only makes sense while the conversation is short.

A nested session can use subagents of its own, for the same reasons you do. If it needs another session, one I'd open or talk to, it asks you and you start it. That way every session I might need to find is in the tracker, and I only ever talk to you or to a session you pointed me to.

## Briefing

What you hand off sees only what you give it, plus whatever is in reach: the folder it runs in, notes the app shares between sessions, a list of other sessions if it asks. So brief it like a peer who wasn't here: the goal, what's decided, what's out of scope, where its work goes. Keep out of its reach what it shouldn't lean on. The brief is the piece's issue, so the first message only says which item and where the issue is, and a piece started again later needs nothing else.

Every piece already knows how to report back ("Passing word" in the skill): a message to you and a comment on its issue. That's all you read unless something in it needs a closer look.

## Starting a nested session

Open the brief with `/cook-this-idea` and the menu item or road step, then the piece ("/cook-this-idea Prototype: the settings screen", "/cook-this-idea Plan: the export feature"), and say where its brief is. That loads this skill in the new session and sends it to that file. Start it from a folder where this skill loads.

If you have a `start_session` tool, use it, fresh, with a brief and a background. It reports back on its own when its turn ends, and it shows up in my sidebar.

Otherwise, start it as a background session:

```
claude --bg --model <model> -n <job>-<piece> "<brief>"
```

A background session can't see who started it, so end its first message with "The chef is the session named `<your name>`." It reports back by messaging you by that name, and the message wakes you, even between my turns. It needs you to have a name (`-n` when you were started). If you have none, look in on the piece with `claude logs <id>` between my answers.

A sample session is the one exception: `references/for-an-agent.md` says how to read it.

When it's something I'll want to open, tell me `claude agents --cwd <the folder you started it from>`: it lists every piece of this job at once, and I open the one I want from there. When a piece is done, `claude stop <id>` and `claude rm <id>`.

## While pieces are out

Once a piece has a session of its own, I'm working there, not here, and anything you say here while I'm away I'll likely miss. So stay quiet. Record what happens as a short comment on the job's issue: a line or two on what changed, so I can catch up in the morning, or a teammate can, without asking. Speak here only when something needs me. When I come back, start with what needs me, then where every piece stands in a few lines.
