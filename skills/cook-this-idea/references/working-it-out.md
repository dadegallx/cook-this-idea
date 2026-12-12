# Working it out

The spec says where we're going and names what's still foggy. Fog is anything we don't know yet that could change the shape of the plan, and in software that's usually the details. Asking me lifted what it could. This leg lifts the rest before anyone plans, each bit in the cheapest way it can be lifted, starting where one answer changes the most of what follows. It opens with the menu, in the same message as the spec.

## The menu

Each item has its own file in `references/`, read by whoever works that piece, you here or a session you start. Each item exists because it lifts a kind of fog cheaper than the build would:

- **Look it up** (`look-it-up.md`). The knowledge might already be out there and we just don't have it yet: what an API allows, how another product does it. Find it once and save it. Usually a subagent, running while I answer.
- **Prototype** (`prototype.md`). Iterating on a mock or a throwaway branch is far cheaper than changing design decisions once the whole thing is built. Something I play with until I say "that's it": how it looks, or whether the logic feels right.
- **Try it** (`try-it.md`). Some things nobody has written down, and the quickest way to unblock them is an experiment: try it and see whether it works, with evidence of what happened.
- **For an agent** (`for-an-agent.md`). Anything a model reads (a skill, a prompt, a tool's design, the AI part of an app) needs an eval to show it behaves the way we want: how to write it, and a sample session where it runs for real and I play it.
- **Decide** (`decide.md`). Some choices shape everything after them, like where the data lives or how the parts talk. A wrong one costs far more in the build, so I want to understand these, not just approve them. Each is its own slice, so separate ones can run side by side.
- **Anything else** (`anything-else.md`). A piece that fits none of these.

## Where we stand

This is where we agree what to do next and how deep to go. It isn't a checklist to close before the plan: some fog only shows once other fog has lifted, so the menu is your best reading of today, and it will change. In plain lines I can skim:

- **What's sure**, in a line or two: the destination played back.
- **What's foggy**, one bullet each: what we don't know, why it matters (what happens if we get it wrong), and the item that lifts it. Why it matters is the part I read most: two answers that look alike on the page can lead to very different builds, and that's the kind of choice I want to see.
- **Where to start**: the first move and what it will tell us, what can run beside it, and what waits on its answer. Start with the piece whose answer could change the most. If the experiment fails, the mock was for a different dish.
- **What we can't see yet**, in a line, when you can tell where new questions are likely to come from.

Then say how deep you think I should go, and whether this is a Solo job or a Full kitchen, and why. If we're cooking something standard, I trust you and want few stops. If little is written about what we're doing, I want to see the exact ingredients. A small job gets a small menu: three lines is fine.

Pick each item by what it's for, not by which description fits. Look it up writes down what's known. Try it settles a fact with one experiment. Prototype gives me something to react to. For an agent runs the real thing so I can judge what it does. The edges blur, but each open question has one right item.

At this point I usually make one of two choices, so offer them as buttons: **go with your suggestion**, pieces, depth and way of working as written, or **straight to plan**, when I'm in a rush and trust you to take those decisions for me. For that one, the plan is written as a file I can tweak, with the decisions I'm most likely to reverse listed first. Anything else I'll type. When there's nothing to work out, say so, and suggest going straight to the plan.

## As the fog lifts

Once I've chosen, every piece goes in the tracker. Some start right away; some wait on another piece's answer, so start them when it lands.

Every piece that reports changes what we know. Read its report against the spec and bring the page up to date: what's now sure moves up, as a criterion when it is one; an assumption that broke comes out; new fog gets its line. Then tell me where we stand, inside whatever you show me next: one line when the next move is the same, the menu again when it changed. When an answer makes another piece pointless, drop that piece and tell me why, so nothing I agreed to disappears quietly.

If new fog keeps arriving faster than it lifts, say so: it usually means the destination isn't settled.

## When to plan

We plan when the fog that's left couldn't change the shape of the plan: the kind a builder settles on the way, like a wrong wire. When you propose the plan, say so in a line, with what's still assumed, so I can stop you if one of those matters more to me than you thought.
