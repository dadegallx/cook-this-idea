# Cook this idea

One session takes an idea from a vague first line to something finished, and stays with it the whole way. Whatever can be split off spins out into nested sessions, so the main one never loses the thread.

## The kitchen

I'm the manager, Claude is the chef. Like any manager, I'm looking for the balance between hovering over the stove and not knowing what's being cooked. Too close, and I end up doing the work myself and burn out. Too far, and I stop feeling the dish is mine. On a complex dish Claude becomes a head chef running a whole kitchen, and the decisions happen in nested sessions where I talk to each piece directly. How much I decide and how much I leave to Claude is mine to choose on every job, and that choice is what this skill is built around.

## A job, start to finish

You type the idea, as vague as it is, and let the session run. Claude first asks the questions that shape the destination: where we're going and how we'll know we got there.

```
> /cook-this-idea I keep missing review requests on GitHub. Something that nudges me.

  What is this for?
  ❯ A tool I'll use every day   (my pick)
    Something other people will use
    Something to learn from
    Something for fun
```

Then we work out what it takes to get there: an eval, a prototype, a few architecture decisions, usually a mix, and each answer can open new questions. Or I trust Claude's judgement and go straight to the plan.

```
  Where we stand
  Sure    A nudge for review requests, for me, on my Mac.
  Foggy   How loud the nudge is. Too loud and I'll mute it.   → Prototype
          Whether GitHub tells us fast enough.                → Try it
  Start   Both at once, nothing waits on them.

  ❯ Go with your suggestion
    Straight to plan
```

Then, in the same session and without breaking the flow, it builds, reviews, and tastes the dish against what we agreed. And it looks back honestly at what could have gone better.

```
  Looking back
  You steered me twice, both on the prototype: "smaller", "no sound".
  Longest wait: 40 minutes, for your GitHub sign-in after the go.
  Which of these would you want gone next time?
```

This should give you an idea whether it's for you. Flow is the whole point.

## Install

```
/plugin marketplace add dadegallx/cook-this-idea
/plugin install cook-this-idea@cook-this-idea
```

## What it leans on

Other skills, where they help: [`/impeccable`](https://github.com/pbakaus/impeccable) for design, and Anthropic's [`/skill-creator`](https://github.com/anthropics/skills/tree/main/skills/skill-creator) for guidance on writing for other agents.

## Build YOUR own

It's opinionated, built from how I like to work, and it's tested with Claude Code only, with no plans for Codex or other runtimes. Take it as encouragement to build YOUR own.

## Licence

MIT
