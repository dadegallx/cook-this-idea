# Prototype

How a thing looks and feels is hard to describe and easy to judge. I often know it when I see it. So put it in front of my eyes, and iterate on a mock, which costs minutes, instead of on the real build, which costs days.

If you have the impeccable skill, use it to make each direction and to build the one I pick. The way I choose stays as this page says.

## Which question

A prototype answers one of two questions, and they make very different things. Settle which one first, and say it in a line.

- **Does it look right?** How it looks and feels: the screens, the colours, what catches my eye first. This is where directions come in, below.
- **Does the logic feel right?** Whether we've got the right states and the right rules, the kind of thing that reads fine on paper and feels wrong once you push it. This is one page I click through: a button for each thing I can do, the whole state shown after every click, and a few walkthroughs that run the awkward cases, like money going below zero. No directions here: there's one logic, and I'm testing it.

If the thing lives inside something that already has a look, prototype it in there, on a throwaway branch, with the real header and the real data around it: on its own, every option looks fine. Something new gets a page of its own.

## Directions

When it's about the look, show me three directions, never more than five. A direction is only worth showing if picking it changes what gets built, so the directions differ in what's still open and keep what the spec settles. Most of the time a lot is settled, but I don't mind a little creativity on top. When you're unsure how far to stray from the spec, ask me in a line, with your suggestion: it's how I choose how much we diverge.

Make each direction with its own subagent, from its own short brief. One hand making three directions drifts toward three versions of the same one; separate hands stay different.

Show the same moment, with the same made-up data that looks real, in the same frame, so I compare the directions and not how much work went into each. Put them behind one link, with a small bar to flip between them that's clearly not part of the design. Your pick goes first, with why. Then I take one, steal bits from several ("A's pockets with C's inbox"), or ask for three new ones.

## Iterating

Each round: change what I said, put it back in front of me where I can open it in one click, and tell me in a line what changed. If my feedback keeps pulling two ways, name the tension and let me pick. Stop when I say "that's it".

## What you hand back

The prototype as I accepted it, on its throwaway branch or in your piece's folder, a screenshot of each screen, and a short note: what we decided, in plain words, and what the prototype fakes that the build will have to do for real. The build follows the decisions, not the mock's code.

Usually that's enough to build from. Sometimes I also want the look to set the standard for whatever comes after it. That's a `DESIGN.md` at the root of the repo: the look written down as rules a later session can follow, the fonts, the colours, the spacing, the main components, and a few lines on the idea behind them. If the project has none, end with one line offering to write it, so the next screen follows this one instead of starting over. If you have impeccable, its `document` writes it in a standard format other design tools can read.
