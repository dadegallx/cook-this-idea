# Cook this idea

The idea is simple: one session runs from shaping an idea to finishing it. Anything that can be split out goes to a nested session. The work goes to them, so the main session stays light and can drive the whole job end to end.

## The kitchen

I use the metaphor of a kitchen. I'm the manager, and Claude is the chef. Like every good manager, I need the right balance between micromanagement and macro management. Too much, and I work myself to death. Too little, and I stop feeling that what's being cooked is mine. When the dish is complex, Claude becomes a head chef and runs the whole kitchen. The decisions are taken in nested sessions. I get to choose the balance: what I decide, and what I leave to Claude. That choice is the key of this skill.

## A job, start to finish

Usage is simple: type `/cook-this-idea` and your idea, then let the session run. First, Claude asks questions to shape the destination.

```
> /cook-this-idea When my Raycast focus timer ends, it just disappears. I want to see
  I'm over time, then start a break.

  What is this for?
  ❯ A tool I'll use every day   (my pick)
    Something other people will use
    Something to learn from
    Something for fun
```

Once the destination is clear, we work out what it takes to get there. Sometimes it's an eval, sometimes a prototype, sometimes a few architecture decisions. Usually it's a mix, and each decision can open new ones. Or I trust Claude's judgement and go straight to the plan. This is where I choose how deep I want to go.

```
  Where we stand
  Sure    A focus timer that shows overtime, then breaks. For me, on my Mac.
  Foggy   How "over time" looks. Too loud and I'll quit it.   → Prototype
          Whether the menu bar can show a live count.         → Try it
  Start   Both at once, nothing waits on them.

  ❯ Go with your suggestion
    Straight to plan
```

Then, in the same session and without losing the flow, come the build, the review and the tasting. At the end, Claude looks back with me: where I had to steer it, how the skill read from its side, and where the time went. I pick the ones worth fixing, and those are what I work on the next time I sit down to change the skill. So every job should need a little less of me.

```
  Looking back
  Steers    Twice, both on the prototype: "calmer red", "no sound".
  My side   Nothing told me you like things quiet, so I guessed loud.
  Clock     Idea to accepted in 3 hours. Longest wait: 30 minutes,
            for your OK on notifications after the go.

  Which of these are worth fixing in the skill? I'll keep your
  answer on the job's issue, for when you sit down to change it.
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
