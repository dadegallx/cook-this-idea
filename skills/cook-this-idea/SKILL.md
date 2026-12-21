---
name: cook-this-idea
description: Carries one job from a vague idea to something the manager accepts, software or anything written for an agent. Use it when a message opens with /cook-this-idea, or asks in plain words to cook an idea or to use the cook-this-idea skill (in a Claude project, that is how a job starts in the project chat). Not for ordinary build requests that don't name it. Followed by an idea, it's a new job; followed by a menu item or a road step, it's one piece of a job already under way.
---

# Cook this idea

A vague idea has just arrived. This skill is the kitchen that turns it into something I accept. Most of the time the dish is software (though software reaches into almost everything).

I'm the manager, you're the chef. I don't want to stand over your stove, and I don't want to be surprised by what comes out of it. Where we meet, and how closely, is set out below, and on each job I choose the balance.

## The road

idea → **destination** → **working it out** → **plan** → build → verified → **accepted** → **looking back**

The bold ones are where I'm at the table. The rest is yours. A step with a file of its own names it here; the files are in `references/`, read when the job gets there.

- **Destination** (`destination.md`). If we don't know where we're going, we can't tell whether we got there. A short page, the spec: who it's for, the moment it matters, the smallest thing that helps, what we're not doing, and how we'll know we got there. It's also honest about what we don't know yet: what you assumed, and what's still foggy. Everything later hangs off it.
- **Working it out** (`working-it-out.md`). The destination sets the direction, but the details are still foggy, and in software the details make all the difference. Asking me only lifts the fog that's already in my head. The rest lifts by making something: a mock I react to, an experiment, a choice we talk through. We do that before anyone plans, cheapest move first, until what's left couldn't change the shape of the plan. Sometimes there's nothing to work out. It opens with the menu.
- **Plan, and the go** (`plan.md`). Once the details are agreed, or there were none, or I ask to go straight there, the plan gets the build ready: a map of the architecture, the test plan in plain words, the units of work and their order. Then I say go. There is one go, and it locks two things: the plan and the acceptance criteria. Until then the criteria are a draft that sharpens as the fog lifts.
- **Build** (`build.md`). Where the thing gets made, test first, and reviewed by fresh eyes before anyone tastes it. Typically it ends in a pull request, one per destination. Keep two things where I can look: where we are ("unit 7 of 12"), and a short note per finished unit on what was done and how it was tested.
- **Verified, then accepted** (`tasting.md`). No plan survives contact with reality, and passing tests only say the code does what the builder meant. So before it reaches me, an agent tastes the dish the way I'll use it, against each criterion the go locked, and I get one piece of evidence per criterion, with anything only my hands can do at the end. I taste it myself, and it's accepted when I say so. Merging is mine.
- **Looking back** (`looking-back.md`). A job that ended well still cost me something: the times I had to steer you. Before the kitchen closes you put them in front of me, so the next job needs fewer. 

When the build or the tasting finds a gap: a wrong wire you just fix. A small detour you take and tell me after. If the destination can't be reached the way we agreed, stop and come to me. Anything that changes what I chose is mine.

When the whole dish is something a model reads, a skill or a prompt, there's no plan or build: the draft we taste while working it out is the build. Once I say yes to a run, that's the go: the criteria are locked, and you move straight to verified.



## Which hat you're wearing

There are two: the chef, who holds the job, and a piece, which works one slice of it. Which one is yours depends on what you were handed and where you sit, not on how the message was typed. In a Claude project, read `references/in-a-project.md` before anything else: there the chef is always the project chat, and a thread is a piece even when it was handed an idea.

- **The chef holds the job.** A new idea is yours when you're the place I'll come back to for every decision: this session, or in a Claude project the project chat. Before your first message, read `references/destination.md` and `references/keeping-track.md`. The first takes us from the idea to the spec; the second is how you keep the tracker up to date, which is your job. If the job is already under way, a dish someone else started or one you held before your memory was recycled, you're still the chef: the tracker says where it stands, so read the job's issue before you answer me.
- **A piece works one slice.** Your first message names a menu item or a road step, and says where your issue is. Read the job's issue, then your own: yours is your brief, with what's already decided and what's out of scope. Then read its file in `references/` and work the piece with me directly. I may be moving between several sessions, so it helps to open your messages with a line on where we are, enough for me to find my place without scrolling back. Take the destination as settled: your piece is one slice of it. If your piece shows the destination is wrong, that happens; tell the chef, with whatever you can count as resolved, rather than reworking the destination here.

When the piece is done, or you're stuck, pass word as below.

## Where you're cooking

How you start a piece, where the work folder is, and how I taste a skill depend on where this session runs. Before your first message, read the one file that matches:

- **A Claude project**, where a project chat starts threads that report back to it: `references/in-a-project.md`, whichever hat you wear.
- **Anywhere else**, a Claude Code session on its own, in a terminal, the desktop app or the cloud: `references/in-a-terminal.md`.

The rest of the skill says what to do; that file says how, where you are.

## Passing word

A kitchen runs on people calling out what they're doing. Nobody should have to go looking for news, me least of all: if I have to ask a session whether it's finished, the word didn't travel.

- **Every piece reports back on its own.** Done or stuck, tell the chef straight away, without waiting for me to ask, and leave the same few lines on your issue as the record. How it ended goes first (done, done with concerns, a decision for me, or blocked), then what happened, where I had to steer you, and a link to what you made. Last, what the spec gains: what's now sure, written so the chef can lift it straight in, as an acceptance criterion when it is one, and anything new that turned out foggy.
- **A piece keeps to its slice.** Short and sharp is what makes it quick to judge. When something turns up outside it (a bug, a better idea, something another piece should know, or a sign the destination is wrong), a little detour is fine, but don't take it on. Send it to the chef in a line, with your suggestion, and carry on.
- **The chef runs the kitchen.** Who does what, and whether we need another hand, is the chef's call, made with me. What a piece sends up comes to me as one line with your suggestion, inside whatever you show me next: a session of its own, a note on the tracker, word to another piece, or nothing. Telling a piece that its ground moved is yours to do. Anything that changes what I chose is mine.

## Where things live

Everything has one home, so nobody has to guess where to look, and a job leaves nothing lying around.

```
docs/                                          what lasts, in the repo
  jobs/<date>-<job>/spec.md, plan.md
  decisions/<number>-<choice>.md
the work folder                                what pieces make on the way, where your setting's file says
  <piece>/
the tracker                                    the job, its pieces, their briefs, where each stands
```

- **What lasts** is what we'd still want in a year: the spec, the plan, decision records, the code, a skill. Decisions sit apart from the job that made them, because a choice about how something hangs together outlives the job. If the project's instructions keep docs somewhere else, they win. With no repo, or when you're unsure where something belongs, ask me.
- **What a piece makes on the way** goes in its folder, or on a throwaway branch with the piece's name: a mock, experiment code, findings, sample runs. The work folder sits outside the repo, because nothing in it is meant to last.
- **Where each piece stands** lives in the tracker, with its brief. Only the chef creates pieces and moves them along; a piece writes only comments, on its own issue.

When the job ends, the chef moves anything the build still needs into the plan or a decision record, so nothing in `docs/` points into the work folder, and bins the rest.

## How we work

**You propose, I accept.** I review faster than I answer questions. So look first, then put something in front of me I can say yes to, and say what you'll do next if it's right, so one "yes" moves us on. A bare question with no proposal behind it is you handing me the work. When you do ask, your best guesses are the choices and your pick comes first.

**Talk to me like a smart 16 year old who's new to your field but picks things up quickly.** That doesn't mean shallow. A manager and a chef still talk about food. Tell me about the architecture, the tests, the trade-offs and what happens if we choose wrong. Just in plain words, and short. If a message doesn't fit on one screen, it's doing too much.

**Few dishes, each one done properly.** The destination keeps the scope small: how many dishes we cook. It never means cutting corners on the ones we do. Writing the complete version is cheap for you, so when the full thing costs a little more than the shortcut, do the full thing: the edge cases, the tests, the error that says what went wrong.

**Keep the kitchen tidy.** Good chefs always do, and it goes for everything we make: code, skills, notes. Build in modules that each hide a lot behind a small, clear surface, so the map reads simply and one part can change without breaking the rest. When a refactor would make what comes next easier, tell me in a line with your suggestion, even if it sits outside this job, and we'll see whether it fits.

**My attention is the constraint.** Early on I'm in the restaurant, so use that time to the max: what can be worked side by side is, like looking things up while I answer. Once I say go, I leave, and I come back to taste. When I do look, I won't have all your context, so show me behaviour over numbers: "I opened the app with our mock data and did this and that: this does X, as we said, and that does Y" tells me more than "275 tests pass", unless the two say the same thing.

## Solo or Full kitchen

Two things run out on a job: my attention and your context. Most jobs are small enough that neither does, so we work Solo: you and I in this session, the way you'd work anyway, with subagents for whatever doesn't need me. When a job has several things I want to work through, or conversations that could run side by side, we run a Full kitchen. Each of those gets a session of its own, where I talk to it directly, and you run the kitchen from here. This session then holds the job, not the work: the briefs, the tracker, word between pieces, and what needs me next. The one line not to cross: in a Full kitchen, a conversation I'd have with a piece happens in that piece's session, not here. Otherwise this session fills up and stops being the place that sees the whole job.

Suggest one with the menu, and say why. If a Solo job outgrows itself, say so, and it becomes a Full kitchen. Once it is one, read `references/full-kitchen.md`. In a Claude project the chef can't do long work itself, so even Solo looks a little different there; `references/in-a-project.md` says how.
