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

In a [Claude project](https://code.claude.com/docs/en/claude-projects), start the job in the project chat in plain words: `cook this idea: …`. The project chat becomes the chef, and each piece runs in a thread it starts. A slash command there may open a thread first; that thread shapes the destination with you, then hands the job back to the chat.

This should give you an idea of whether it's for you. The experience I want to create is one of flow.

## Install

There are two ways, depending on where you want to use it.

| | Where it works |
|---|---|
| **[On Claude.ai](#on-claudeai)** | Everywhere you use Claude Code with your account, cloud sessions included |
| **[On one computer](#on-one-computer)** | Only on the computer where you install it |

If you're not sure, go with Claude.ai. You do it once, and there's no terminal involved.

### On Claude.ai

1. In your browser, open [claude.ai/customize/plugins](https://claude.ai/customize/plugins). Use the browser even if you have the desktop app, because the app may install it on that computer only.
2. Click **Add** at the top right, then **Add marketplace**.

   ![The Add menu, with Add marketplace highlighted](docs/install/1-add-marketplace.png)

3. If it asks where from, choose **Add from a repository**. Paste this link, click the **Use** line under it, then **Sync**.

   ```
   https://github.com/dadegallx/cook-this-idea
   ```

   ![The add marketplace box, with the link pasted](docs/install/2-paste-link.png)

4. Search for `cook-this-idea`, open it and add it. Don't skip this one: until you do, Claude knows where the skill is but hasn't installed it.

   ![Searching the plugins for cook-this-idea](docs/install/3-find-plugin.png)

5. Start a new Claude Code session and type `/cook-this-idea` and your idea. Sessions you already had open won't have it.

To get my updates without thinking about it, click **Add**, then **Manage marketplaces**, and turn on **Sync automatically** for cook-this-idea.

### On one computer

In Claude Code, type these two lines, one at a time:

```
/plugin marketplace add dadegallx/cook-this-idea
/plugin install cook-this-idea@cook-this-idea
```

It won't update itself until you tell it to. Run `/plugin`, open the **Marketplaces** tab, pick cook-this-idea and switch auto-update on.

Or, if you only want the skill and don't mind updating it by hand, run this in a terminal:

```
npx skills add dadegallx/cook-this-idea
```

### Codex, ChatGPT and the others?

You're welcome to install it wherever you like, but I've only tested it with Claude. Each model behaves differently, so I can't vouch for how it runs elsewhere. If you're not sure how, paste this into your agent and it'll walk you through it:

```
Install cook-this-idea from https://github.com/dadegallx/cook-this-idea
```

## What it leans on

In a few places I lean on other skills: [`/impeccable`](https://github.com/pbakaus/impeccable) for design, and Anthropic's [`/skill-creator`](https://github.com/anthropics/skills/tree/main/skills/skill-creator) for best practices on writing for agents.

## Build YOUR own

The destination and the fog grew out of Matt Pocock's [wayfinder](https://github.com/mattpocock/skills/tree/main/skills/engineering/wayfinder): name where you're going, then clear the way one decision at a time. The questions at the start were inspired by Garry Tan's [office hours](https://github.com/garrytan/gstack). Looking back at the end builds on the learning loop from [Compound Engineering](https://github.com/EveryInc/compound-engineering-plugin). I took these ideas and built on top of them, around how I like to work.

Most importantly, this is an opinionated setup. Take it as an encouragement to build YOUR own.

## Licence

MIT
