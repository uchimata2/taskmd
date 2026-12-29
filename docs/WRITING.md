# Writing for strangers

Read this before you write or change a text that somebody reads before they have installed taskmd. Which texts those are is
in [`PUBLISHING.md`](PUBLISHING.md) §1.

**This file wins over a rewriting tool.** A tool such as the humanizer finds sentences that sound like a machine. A text can
pass it and still be flat, or leave its reader without an answer. So the tool is one step here and not the method. Its rule
on dashes stands, by the decision in [`PUBLISHING.md`](PUBLISHING.md) §2.

## 1. The reader

Somebody who uses Claude Code, searched for something and landed on the page. They give it half a minute, and want to know, in
this order:

1. What is it?
2. Is it for me, and when is it not?
3. What does it look like when it runs?
4. How do I try it, and what do I need for that?
5. What is the catch?

Somebody who uses taskmd already and looks up a rule is another reader. Give them another page and link it. A page that
serves both loses the first one.

## 2. The steps

1. **List the facts** the text has to carry, each with the command or the file that shows it. The text says what the released
   version does, and no plan.
2. **Put them in the order of §1.** What answers none of the five questions goes to another page, or out.
3. **Write it** in the voice of §3.
4. **Look for patterns** with the humanizer, as [`PUBLISHING.md`](PUBLISHING.md) §2 says.
5. **Test it on cold readers**, §4.
6. **Compare it with the list.** Each fact is there and still true, or was left out on purpose.
7. **Show the owner** the draft, what the readers understood, what they missed and what you changed. Nothing is published
   before their yes.

## 3. The voice

Somebody who made a tool explains it to a colleague across a table: friendly, sure of the facts, and done when the point is
made.

- **Say what happens, not what it is called.** *The far end of every link is generated* becomes *You write in the newsletter's
  file that it waits for the photos, and the photo task shows it too.*
- **Show it.** A few lines of real output say more than a claim about them. Copy them from a run. If you leave lines out, say so.
- **Talk to the reader**: *you*, a verb, and contractions where you would say them. Where the maker speaks, it is *I*.
- **Put something concrete into each example**: a file name, a command, a task that somebody could really have.
- **Give the reason in a few words, and never the defense.** The page does not argue. What was rejected, what was measured and who
  found it belong to the task.
- **Use an absolute word only where the fact is absolute.** *No list can be wrong* is false as soon as somebody types a wrong id.
- **Give a figure only where the figure is the point.** An exact count of anything else sounds as if a machine had written it.
- **Leave our own words at home**: task ids, *binding*, *edge*, *slot*, *umbrella*. If the reader needs one, explain it where it
  first stands.
- **Vary the sentences.** At most one in a paragraph hangs its explanation on a colon. No row of short punchlines, and no
  paragraph that ends on a wise saying.
- **Say the catch, and say it early.** What it is not good for, what is untested, what it needs. Readers trust the rest more for it.
- **A dry joke is welcome** once the message has landed, and never as the opening. The owner judges when it is too much.
- **American spelling.**

## 4. The cold reader

You know taskmd too well to see what a text leaves out. So somebody reads it who knows nothing: a fresh session of a small model,
Haiku, and Sonnet for a second view. A strong model fills gaps that a person in a hurry falls into, so here the small one is
the better reader.

**It gets what a visitor sees and nothing else**: the questions in [`cold-reader-questions.txt`](cold-reader-questions.txt), then the
text, and for a page of GitHub also its *About* line, topics and counts. Put both into one file and start it in an empty folder:

```bash
claude -p --model haiku --safe-mode --tools= --no-session-persistence < questions-and-page.txt
```

**`--safe-mode` is what makes it cold.** Without it, a session in an empty folder still gets your own `CLAUDE.md`, and that may name the
project. It still sees your account's address and the path of the folder, so do not name the folder after the project. The
first question asks what it was given. If the answer names the project, the reading does not count.

**Reading the answers**

- **A misreading is a fault of the text.** Compare each answer with what you meant, and repair the text.
- **A wish is one reader's taste.** Two readers who miss the same thing are more than that.
- **The number is a message and not a target.** What would change it tells you more.
- **Two rounds of two readers**, each round with fresh ones, because a repair can make a new misreading. What is misread after the
  second goes to the owner together with the draft. Going on until somebody agrees proves nothing.
