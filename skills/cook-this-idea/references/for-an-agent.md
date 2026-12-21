# For an agent

When the dish is read by a model (a skill, a prompt, a tool's design, the AI part of an app), nobody knows what it will do until it reads the words. So I judge what it does, not what the words say. That takes two things: the words, and a surface where I see what the model does with them and tell you what I think.

This isn't Try it. Try it settles a fact: "will the API take a whole PDF in one request?" One experiment, an answer, and the code is thrown away. An eval settles a judgement about behaviour: "does it sort the support emails into the right piles, and explain each one the way I'd want?" The same words give different answers on different runs, so it's a loop: you write, it runs on real cases, I look, you change the words. What it leaves behind is a dish I accept, and cases that keep checking it.

## Agree the shape first

Before you write a line, show me one screen: what one run does, step by step, where I come in, what it reaches outside itself (an API, my inbox, a schedule), which files it will have, the surface where I'll judge it, and the two or three choices where choosing wrong costs the most, your pick first. Moving a box on that screen is cheaper than rewriting a draft. Once I say yes, write it.

For how to write it, read `a-good-skill.md`, and the skill-creator skill if you have one. How we taste stays as this page says: skill-creator's own testing runs sessions I can't talk to and grades them without me.

## The surface

Pick the place where I'll judge it, as close as you can to how its real user meets it.

- **A skill or an agent:** a session I can talk to, set up as below.
- **Something that runs on its own,** on a schedule say: trigger one run, show me what it would send and what it would have done, then let me talk to it where it would talk to me.
- **A prompt inside an app,** like a classifier: real inputs with its answers next to them, in a table or a small page where I can mark the wrong ones.
- **The chat part of an app:** the app itself on a throwaway branch, or a mock of it.

A prompt is tasted with everything the app puts around it when it runs: the input, the tools, what came before. Taste it bare and you're tasting something else.

Start with one case, the most common real one. Add more only when I ask, or when the draft has a branch one case won't touch.

## Keep it clean

What's being tasted sees only the draft and what its real user would hand it. If it can read our notes, the spec or my earlier corrections, it performs for the test and tells me nothing. Real data only if it's just read. Anything that would write somewhere real (send, pay, file, delete) runs as a dry run or against made-up data, until I say otherwise.

## When it's a skill: the sample run

A sample is a session started fresh, with only the draft and what its real user would hand it, whose first message is what that user would type. Where it runs, how it loads the draft, how you check it's clean and how you tidy up after depend on where we are: your setting's file has a section on sample runs (`references/in-a-terminal.md` or `references/in-a-project.md`).

Whatever the setting, before I spend time on a sample, check two things, or where you can't see the sample, have me check them as its first steps: the draft loaded, and nothing of ours reached it (the spec, our notes, my memory). If either fails, the run doesn't count. Fix it and rerun without spending my time. Then tell me in two lines who I'm playing and what to watch for.

A sample can't report back, since its first message is only what its real user would type. So when I tell you I'm done with it, read what happened yourself, or ask me for it where you can't.

## From my feedback to the next draft

My feedback comes to you, not into the sample. Fix the cause, not the example: if I corrected one answer, find what in the draft led there and change that. Read the whole run, not just the last answer: if the draft made it waste turns, cut what sent it there. Show me the changed text word for word before it counts as settled, then rerun the same case fresh, so I compare like with like.

Keep each round in your piece's folder, as `iteration-<N>/`: the draft as tasted, each case's first message, its transcript or outputs, and my notes.

## Verified, then accepted

Most of the tasting of a skill or a prompt happens in the rounds above, so by now there's often little left: the draft as I last saw it, run on the cases, and where there's a true answer (these twenty emails belong in these piles) a check that scores it, so I'm not the one counting. How much more it needs is your judgement. Sometimes we never wrote an eval, and then say so. Sometimes it lives inside an app that has to work as a whole, and then the app gets tasted too (`tasting.md`). It's accepted when I say yes after reading a run.


## What you hand back

The draft as I accepted it, where it really lives, and a short note: which cases ran, where I had to steer, and what the checks score.
