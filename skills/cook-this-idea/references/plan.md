# Plan

The plan is the last thing I read before I leave the restaurant. Once I say go I'm away, and the only thing that should reach me is the alarm. So whatever a wrong turn would cost has to be caught here, while it's still words on a page.

Two people read it, at different times. I read it before the go, to check we're building the right thing. The builder reads it after, to build it without needing me. Most of what makes a plan long is for the builder, and most of what makes it useful to me is a few things at the top. Keep the two apart, so I read one short page and the builder still gets everything.

A plan earns its place when the build has more than one unit, runs while I'm away, or holds choices I haven't seen. When none of these is true, skip it and tell me in a line why: the destination already says what to do, I'm staying while you build it, working it out already made the real thing, or the dish is an answer rather than software. A skill or a prompt is the clearest case: the run I said yes to is the build. Skipping the plan never skips how we'll know: I still get the evidence for each criterion before I accept. With no plan, the criteria lock when I tell you to build.

## Who writes it

In Solo, the chef writes it, and a small job often needs none (above). In a Full kitchen, it's a piece of its own, with its own issue, like anything on the menu. A plan worth writing is big work: reading the code, cutting the units, checking them against each other. It's also something I go back and forth on, and that's what a piece's session is for. Starting fresh costs it nothing, because everything it needs is already written down: the spec, the decision records, what the pieces handed back.

## Built right is yours, so settle it first

"Is it built right?" is your question, not mine, so answer it before I see anything. Once the plan is drafted, give it to a fresh pair of eyes, a subagent that wasn't in our conversation. You wrote the plan, so you read what you meant; a fresh reader reads what's there. Ask it whether something already exists that does part of the job, whether a smaller change gets the same result, which failure would go unnoticed, and which units would trip over each other. Fix what it finds. If a fix changes something I chose, it goes in front of me with your other choices, below.

## What I read

In this order, because it's the order of what I'm most likely to change.

**What you chose for me.** Every choice you made that I didn't see you make. On "straight to plan" that's most of them; after a long working-it-out it may be none. Anything still under "What you assumed" or "Still foggy" on the spec is one of these choices, and so is a criterion I never agreed with you in conversation: put them here for me to confirm, and don't build on them until I have. Then what you considered and decided not to build, a line each on why and on what would change your mind. Mistakes about the right thing hide in choices I never saw, and the list of what's left out is how I catch something I assumed was in.

**How we'll know.** For each acceptance criterion, how an agent will check it, through the same door I'd use, and the evidence I'll get. This is the promise the tasting keeps. The criteria were a draft until now: this is the final list, and my go locks it. If a criterion has no way to be checked, better to find out now than at the end.

**The map.** What it talks to outside itself, and the modules, with what each one hides. I won't read the code, but I can tell a few deep modules from a tangle, and the tangle is what makes the next change expensive. A picture a decision record already drew gets a link, not a second copy. The flow, the data or the contracts get a picture only while a question about them is still open.

**The tests, in plain words.** What each kind of test catches and what it can't, what isn't tested and why, and which failures would happen silently and what we do about them. A silent failure is the one a user finds before we do. If part of the thing is a model's answer, say which checks are evals, since a model isn't tested like a function. All this is so that "208 tests pass" means something to me when I read it later.

**The units.** How many, which start together, which wait, and for each one a line on what I'd see working when it's done. "Unit 7 of 12" only tells me something if I know what unit 7 was. A unit that ends in something I could see working can be checked; a layer, "all the database", can't.

This part fits on a screen or two. If it doesn't, the job is probably two jobs, and that's worth telling me.

## What the builder reads

The units' briefs go at the end of the plan, after everything I read, the way a decision record keeps the builder's detail last. Keeping them in the plan means the fresh eyes check them against each other, and they last with the rest of it. The builder starts with nothing but its brief, so the brief carries what the builder needs and I don't: the parts it touches, the tests it adds, what it waits on, how to tell it's done, and what can't be known until someone builds it. Link to the decisions it rests on rather than copying them, so a change in one place reaches every unit.

Cut the units so each one ends in something that works, and so two units running at the same time don't touch the same parts. Anything several units share is made by one of them, and the others wait for it. That's what lets the build run while I'm away without anyone needing to ask.

## The go

Once I say go I'm away, so anything the build or the tasting will need from my hands comes first: a permission, a sign-in, a key, a consent prompt, a second screen plugged in. Ask for it as soon as you can see it, well before the plan is on the page, so that by the go nothing is waiting on me. That's the ideal; reality sometimes turns one up later, and then it's one line.

When it's ready, put the plan on the page, under the spec it serves, with the skill's render script: that's where I can hold each piece of evidence against its criterion. Send me the link, a few lines (how many units, what starts first, what you'd most likely get wrong) and a button to go. If I change something, change the plan and show me again; there's still only one go. After it the criteria hold still: changing one changes what I chose, so it comes to me.

I say go where I've been reading the plan. If that's a piece's session, pass it straight to the chef: the chef files a piece for each unit and starts the build.

## What you hand back

The plan, where things last, with the units' briefs at its end.
