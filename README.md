# Cook this idea

The idea is simple: one session runs from shaping an idea to finishing it. Anything that can be split out goes to a nested session. The work goes to them, so the main session stays light and can drive the whole job end to end.

## The kitchen

I use the metaphor of a kitchen. I'm the manager, and Claude is the chef. Like every good manager, I need the right balance between micromanagement and macro management. Too much, and I work myself to death. Too little, and I stop feeling that what's being cooked is mine. When the dish is complex, Claude becomes a head chef and runs the whole kitchen. The decisions are taken in nested sessions. I get to choose the balance: what I decide, and what I leave to Claude. That choice is the key of this skill.

## A job, start to finish

Usage is simple: type `/cook-this-idea` and your idea, then let the session run. First, Claude asks questions to shape the destination.

```
> /cook-this-idea I keep missing review requests on GitHub. Something that nudges me.

  What is this for?
  ❯ A tool I'll use every day   (my pick)
    Something other people will use
    Something to learn from
    Something for fun
```

Once the destination is clear, we work out what it takes to get there. Sometimes it's an eval, sometimes a prototype, sometimes a few architecture decisions. Usually it's a mix, and each decision can open new ones. Or I trust Claude's judgement and go straight to the plan. This is where I choose how deep I want to go.

```
  Where we stand
  Sure    A nudge for review requests, for me, on my Mac.
  Foggy   How loud the nudge is. Too loud and I'll mute it.   → Prototype
          Whether GitHub tells us fast enough.                → Try it
  Start   Both at once, nothing waits on them.

  ❯ Go with your suggestion
    Straight to plan
```

Then, in the same session and without losing the flow, come the build, the review, the tasting, and a solid reflection on what could have gone better.

```
  Looking back
  You steered me twice, both on the prototype: "smaller", "no sound".
  Longest wait: 40 minutes, for your GitHub sign-in after the go.
  Which of these would you want gone next time?
```

This should give you an idea of whether it's for you. The experience I want to create is one of flow.

## Install

```
/plugin marketplace add dadegallx/cook-this-idea
/plugin install cook-this-idea@cook-this-idea
```

## What it leans on

In a few places I lean on other skills: [`/impeccable`](https://github.com/pbakaus/impeccable) for design, and Anthropic's [`/skill-creator`](https://github.com/anthropics/skills/tree/main/skills/skill-creator) for best practices on writing for agents.

## Build YOUR own

It's built and tested with Claude Code. I don't plan to support other runtimes like Codex. Most importantly, this is an opinionated setup, built from how I like to work. Take it as an encouragement to build YOUR own.

## Licence

MIT
