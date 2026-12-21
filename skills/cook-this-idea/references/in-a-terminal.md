# In a terminal

Read this when this session is a Claude Code session on its own: in a terminal, the desktop app, or a cloud session that isn't part of a Claude project. It says how the verbs in the rest of the skill work here.

## The work folder

`~/.cache/cook-this-idea/<project>/<date>-<job>/`, one folder per piece inside it. It sits outside the repo and outside anything synced, because nothing in it is meant to last. `<project>` is the repo's name, or the project folder's.

In the cloud you can't reach that folder, so push what a piece makes to a throwaway branch named after the piece instead.

## Starting a piece's session

If you have a `start_session` tool, use it, fresh, with a brief and a background. It reports back on its own when its turn ends, and it shows up in my sidebar.

Otherwise, start it as a background session:

```
claude --bg --model <model> -n <job>-<piece> "<brief>"
```

A background session can't see who started it, so end its first message with "The chef is the session named `<your name>`." It reports back by messaging you by that name, and the message wakes you, even between my turns. It needs you to have a name (`-n` when you were started). If you have none, look in on the piece with `claude logs <id>` between my answers.

When it's something I'll want to open, tell me `claude agents --cwd <the folder you started it from>`: it lists every piece of this job at once, and I open the one I want from there. When a piece is done, `claude stop <id>` and `claude rm <id>`.

## Sample runs: the room

Each sample runs in a room: its own folder at `~/.cache/kitchen-rooms/<dish>-i<N>-<sample>/`, outside the job and outside anything synced. It sits under the home folder because anywhere else Claude stops to ask whether the folder can be trusted. In the room:

- The draft, in `.claude/skills/<name>/`.
- What its real user would hand it: files, an export, the project's own instructions.
- `.claude/settings.json` holding `{"claudeMdExcludes": ["<home>/.claude/CLAUDE.md"]}` with the real home path, so my own instructions stay out.

Start it as a background session, so I can talk to it for as many turns as it takes. Its first message is what its real user would type, opening with `/<skill-name>` so it loads the way it will for real:

```
cd <room> && claude --bg --setting-sources project --model <model> -n <dish>-i<N>-<sample> "<first message>"
```

Here, checking it's clean means reading its transcript (in `~/.claude/projects/`, the folder named after the room's path): the skill loaded, and it read nothing outside the room. Check the same for any session it started, and that my memory notes stayed out: no "Memory Index" in its transcript and no reads under `~/.claude/memory`.

With the two lines on who I'm playing, give me the command that shows every sample at once: `claude agents --cwd ~/.cache/kitchen-rooms`. If you can open a terminal tab for me (a `run_in_terminal` tool), run it there, so they're one click away.

When I tell you I'm done with a sample, read its transcript yourself.

When a round is over, stop and remove its sessions (`claude stop <id>`, then `claude rm <id>`) and bin its rooms.
