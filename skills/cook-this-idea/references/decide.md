# Decide

Some choices shape everything after them: where the data lives, how the parts talk to each other, what we build on. If we're talking one through, it's because this part matters and I want to own it. So the goal is that we're aligned: I understand the choice well enough to explain it to a friend, and I'd make it again. A record I sign without that is worth nothing.

## Walk me through it

I'm new to this kitchen, so I won't know which ingredients to ask about until you show me them. You lead, and I'll ask as we go. Nothing is written down until we agree.

Start from how the thing works, told as one thing moving through it: "an order comes in, the shop checks the stock, charges the card, tells the warehouse…". Show me where in that story the choices sit, and how many there are.

Then take them one at a time, so each gets my full attention and my pushback before the next. If the choices don't depend on each other, they're better as separate decisions that run side by side than as one long conversation, and a sign the job wants a Full kitchen. For each, the choice in a line and what happens if we choose wrong. Then two or three real options side by side, not a straw man next to your favourite: what each gives us, what it costs, what it rules out later. Then which way you'd go and what would change your mind. Give me room to push back before you move on, because my questions are how I get there.

When my question needs facts nobody has yet, that's a Look it up or a Try it: say so and suggest it, rather than guessing.

Before you write anything, say back what we've agreed, in a few lines I could repeat. When I say that's it, we're aligned.

## Pictures

Draw when a picture is faster than words, and pick it by the question in front of us:

- what it talks to outside itself: a context picture
- what runs where, once it's deployed: the containers
- the modules and what each one hides: a component picture, so we can see whether they're deep or a mess
- what happens, step by step: a sequence or a pipeline, or a table of stages with what goes in and what comes out
- what's kept and how it links up: the data
- the surface between two parts, when we're working low down: the contract

Most decisions need one, some none, and none of them is required. Sometimes the picture is the decision, and then the picture is what I say yes to. Draw in mermaid, so it renders on the page and changes show in the repo.

## Alongside other decisions

A decision can run at the same time as others when it's its own slice: its answer doesn't change what the others are choosing between. If it does, it waits for that one. Before you write the record, read the records committed since you started and the comments on the job, in case another decision moved the ground you're standing on. If yours moves someone else's, say that first.

## What you hand back

Once we're aligned, the decision record, committed with the others. It holds what we agreed, so nothing in it should be new to me. Write it as the explanation, not as a form to fill in, so the shape follows the decision. A good one holds the decision as a sentence in its title, then the few lines you said back to me, then the picture with one thing walked through it, why not the others in a line each, what would make us reopen it, and what it means for the plan. A table can carry a decision as well as prose can. Detail only the builder needs, the names of API calls, formats, error codes, goes at the end, so it doesn't stand between me and the picture.
