# In a Claude project

Read this when this session is part of a Claude project: the project chat, or one of the threads it started. A project is one chat where I always land, and threads the chat starts to do the work, each a session of its own that reports back to it. That shape decides who wears which hat, and how the verbs in the rest of the skill work here.

## The chef is the project chat

The chat is the one place I come back to. It can start threads, brief them and message them later, and a thread's report wakes it on its own. That's the chef's whole job, so in a project the chef is always the chat, never a thread, and every call that's mine (accepting the spec, the menu, the go, acceptance) is put to me there, except in Solo, and the first menu when the destination happened in a thread (below). A thread is always a piece; in Solo, that piece is the whole job.

The chat has two limits, and the rest of this page works around them.

- **It stays light.** While one of its tool calls runs, it can't read my next message. So long work never happens in the chat: reading a codebase, research, building, a long draft. Quick things are fine: a short question, a look at what I pointed to when it's a page or two, the spec, moving an issue, a comment, rendering and putting up the page. Anything longer is a piece, in a thread.
- **It forgets.** Its memory is summarized as it grows, and now and then a fresh chat takes over from a summary of recent messages and threads. The fresh one keeps the role, but answers I gave inside a thread don't come with it. So the job lives where a fresh chat reads it: the job's issue, with the spec linked from it. Whenever you can't see how we got here, read the job's issue before you answer me. And an answer that changes the spec lands in the spec, never only in a thread.

## How a job starts

- **In plain words in the chat**, "cook this idea: …" or "use the cook-this-idea skill: …": the chat is the chef from the first message. File the job, then start the destination in the chat: short questions as cards, one per turn. If looking first means reading a codebase, or it turns into a long interview, hand the destination to a thread with a brief, and carry on from its report.
- **With `/cook-this-idea <idea>`**, the project may open a thread for it before the chat gets a say. If you're that thread, you're the destination piece, not the chef, even though you were handed an idea. Say so to the chat in a line, and ask it to file the job and your piece; read your issue once it's there. Work the destination with me in the thread, and put the spec and the first menu to me there, as anywhere: one yes, Solo or Full kitchen included. If it's Solo, you carry on in this thread (Solo, below). If it's a Full kitchen, hand the chat the spec, the menu I accepted and the pieces to start as your closing word, mark your thread done, and stop. From then on the chat runs the kitchen: it starts the pieces, and every later round of the menu, the go and acceptance happen in the chat. A thread left open after its hand-over sits in my list as if it still needed me.

## Solo is one thread

A Solo job in a project runs in one thread from the destination to accepted, the way Solo runs anywhere: we talk there, and the menu, the go, the build and the tasting happen there. It's the thread that worked the destination, or, when the destination happened in the chat, one thread the chat starts with the spec as its brief. Never a second thread just to hand over.

The chat still holds the job. It filed it, it moves the issue on the thread's word, and it's where I land if I lose my place. So the thread passes word to the chat at each step that's mine: spec accepted, the go, ready to taste, accepted. If the job outgrows one thread, say so: the thread hands the chat what's settled, and the chat becomes the chef of a Full kitchen.

## Pieces are threads

Only the chat can start a thread, so every piece's session is a thread the chat starts, with the brief as its first message. Open the brief in words, "Use the cook-this-idea skill for one piece:", then the menu item or road step and where its issue is, so it loads the skill even where a slash command wouldn't. A nested session here is always a thread; there are no forks. Work that doesn't need me still goes to a subagent, as anywhere. A thread that needs another session asks the chat to start it. When a piece is done and its word has reached the chat, its thread marks itself done, so my list holds only what's still cooking or waiting on me.

The menu is never done in one go: each piece that reports can lift fog, add some, or open a piece that waits on it. In a Full kitchen that loop is the chat's, as it is the chef's anywhere: a report wakes it, it brings the spec up to date, puts the new menu to me when it changed, and starts what's now ready.

Passing word runs through the chat. A thread can't post in the chat; it reports to the chat, and the chat passes on what needs me, staying quiet otherwise, as `references/full-kitchen.md` says for pieces that are out. A thread speaks to another thread only when their work depends on each other; everything else goes through the chat, so it keeps seeing the whole job.

I talk to a piece in its own thread. A message I write in the chat about a piece reaches it only if the chat passes it on, so pass it on.

## The work folder

The project's files are shared by every thread and outlast them all, so the work folder is a folder there: `kitchen/<date>-<job>/<piece>/` in the project's files. What lasts still goes in the repo.

## Sample runs: a sandbox project

A sample of a skill needs its real surroundings, and in a project those include the chat, which no other kind of session has. So a sample runs in a project of its own.

- **A test copy, beside the live one.** Build the draft as a plugin under its own name, the skill inside renamed to match (`cook-this-idea-test` for this skill), so I can upload it without touching the one I use every day.
- **A fresh project for each run**, with nothing in it its real user wouldn't bring: no memory, no instructions of ours, no notes. A project that watched us design the answer performs for the test.
- **I drive it.** You can't open another project's threads, so I play the user there and bring back what happened, in words or screenshots. Give me numbered steps, the exact first message, and what to watch for. Checking that it's clean is mine there, so put it in my steps: the test copy loaded (asking the chat which cook-this-idea skills it sees settles it), and the project was fresh.
- **To test picking a job back up,** Restart Claude, under Project settings > Advanced, swaps in a fresh chat mid-job.
