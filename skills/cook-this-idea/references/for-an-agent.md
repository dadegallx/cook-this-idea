# For an agent

When the dish is read by a model (a skill, a prompt, a tool's design, the AI part of an app), nobody knows what it will do until it reads the words. So I judge what it does, not what the words say. That takes two things: the words, and a surface where I see what the model does with them and tell you what I think.

This isn't Try it. Try it settles a fact: "will the API take a whole PDF in one request?" One experiment, an answer, and the code is thrown away. An eval settles a judgement about behaviour: "does it sort the support emails into the right piles, and explain each one the way I'd want?" The same words give different answers on different runs, so it's a loop: you write, it runs on real cases, I look, you change the words. What it leaves behind is a dish I accept, and cases that keep checking it.

## Agree the shape first

Before you write a line, show me one screen: what one run does, step by step, where I come in, what it reaches outside itself (an API, my inbox, a schedule), which files it will have, the surface where I'll judge it, and the two or three choices where choosing wrong costs the most, your pick first. Moving a box on that screen is cheaper than rewriting a draft. Once I say yes, write it.

If you have a skill-creator skill, read it for how to write. How we taste stays as this page says: its own testing runs sessions I can't talk to and grades them without me.

## What I like in a skill

I read every line of the skills we make, and I want to be able to say why each one is there. The ones I like have a few things in common.

- **It sounds like its author.** One person talking to another, in their own voice, with the reason beside each ask. Not a policy, not a checklist. If a paragraph could sit in anyone's skill unchanged, it probably isn't saying much yet.

- **Plain words, and one picture.** Written for a smart reader new to the field. One picture that runs through the whole skill, a kitchen say, carries a lot of meaning in very few words, as long as it explains and doesn't decorate.

- **Built like good software.** Each file has one job, one reader, and one moment when it's read. Each fact has one home: nothing is said twice, and no file leans on another to finish its thought. What might change, which tracker or which app, sits behind a small surface, so a new option is a new section, not a rewrite.

- **Shapes, not templates.** Say what a good result holds and let the model lay it out. A fixed template only fits the case you pictured when you wrote it.

- **Reasons over rules.** Give a smart reader the why and it handles the cases nobody pictured. A rule covers only the case its writer had in mind, and a pile of them starts to fight. The few worth keeping are lines not to cross, drawn where something actually went wrong, with their reason beside them.

- **Concrete.** An example from a real job, "does the payments API let us refund part of an order?", teaches more than a description of what a good example would be.

## When the dish is this skill

This skill gets better the same way it makes anything else: as a job, with me at the table. It's the other half of looking back. Every job ends with a look-back, and a sit-down is where I act on them. So you don't start from a blank page, you start from what happened: the look-backs of the jobs since last time, and my own notes if my instructions say where I keep them.

- **Start from what repeats.** Across jobs, or inside one.
- **The best fix leaves the skill easier to hold in the head.** Sometimes that's a new line, drawn where something went wrong. As often it's a better reason, several lines boiled down into one principle that covers them, or a rethink of a whole part. A skill that only grows gets followed worse, so I steer more, and it grows again.
- **When the model changes, ask first what can go.** A line written around a weakness the new model doesn't have is just weight. Take it out, rerun a job we've done before, and see whether the steer comes back.

## The surface

Pick the place where I'll judge it, as close as you can to how its real user meets it.

- **A skill or an agent:** a session I can talk to, in a room (below).
- **Something that runs on its own,** on a schedule say: trigger one run, show me what it would send and what it would have done, then let me talk to it where it would talk to me.
- **A prompt inside an app,** like a classifier: real inputs with its answers next to them, in a table or a small page where I can mark the wrong ones.
- **The chat part of an app:** the app itself on a throwaway branch, or a mock of it.

A prompt is tasted with everything the app puts around it when it runs: the input, the tools, what came before. Taste it bare and you're tasting something else.

Start with one case, the most common real one. Add more only when I ask, or when the draft has a branch one case won't touch.

## Keep it clean

What's being tasted sees only the draft and what its real user would hand it. If it can read our notes, the spec or my earlier corrections, it performs for the test and tells me nothing. Real data only if it's just read. Anything that would write somewhere real (send, pay, file, delete) runs as a dry run or against made-up data, until I say otherwise.

## When it's a skill: the room

Each sample runs in a room: its own folder at `~/.cache/kitchen-rooms/<dish>-i<N>-<sample>/`, outside the job and outside anything synced. It sits under the home folder because anywhere else Claude stops to ask whether the folder can be trusted. In the room:

- The draft, in `.claude/skills/<name>/`.
- What its real user would hand it: files, an export, the project's own instructions.
- `.claude/settings.json` holding `{"claudeMdExcludes": ["<home>/.claude/CLAUDE.md"]}` with the real home path, so my own instructions stay out.

Start it as a background session, so I can talk to it for as many turns as it takes. Its first message is what its real user would type, opening with `/<skill-name>` so it loads the way it will for real:

```
cd <room> && claude --bg --setting-sources project --model <model> -n <dish>-i<N>-<sample> "<first message>"
```

Before you tell me it's ready, read its transcript (in `~/.claude/projects/`, the folder named after the room's path) and check two things: the skill loaded, and it read nothing outside the room. Check the same for any session it started, and that my memory notes stayed out: no "Memory Index" in its transcript and no reads under `~/.claude/memory`. If any of it fails, the run doesn't count. Fix it and rerun without spending my time.

Then tell me in two lines who I'm playing and what to watch for, and the command that shows every sample at once: `claude agents --cwd ~/.cache/kitchen-rooms`. If you can open a terminal tab for me (a `run_in_terminal` tool), run it there, so they're one click away.

A sample can't report back, since its first message is only what its real user would type. So when I tell you I'm done with it, read its transcript yourself.

When a round is over, stop and remove its sessions (`claude stop <id>`, then `claude rm <id>`) and bin its rooms.

## From my feedback to the next draft

My feedback comes to you, not into the sample. Fix the cause, not the example: if I corrected one answer, find what in the draft led there and change that. Read the whole run, not just the last answer: if the draft made it waste turns, cut what sent it there. Show me the changed text word for word before it counts as settled, then rerun the same case fresh, so I compare like with like.

Keep each round in your piece's folder, as `iteration-<N>/`: the draft as tasted, each case's first message, its transcript or outputs, and my notes.

## Verified, then accepted

Most of the tasting of a skill or a prompt happens in the rounds above, so by now there's often little left: the draft as I last saw it, run on the cases, and where there's a true answer (these twenty emails belong in these piles) a check that scores it, so I'm not the one counting. How much more it needs is your judgement. Sometimes we never wrote an eval, and then say so. Sometimes it lives inside an app that has to work as a whole, and then the app gets tasted too (`tasting.md`). It's accepted when I say yes after reading a run.


## What you hand back

The draft as I accepted it, where it really lives, and a short note: which cases ran, where I had to steer, and what the checks score.
