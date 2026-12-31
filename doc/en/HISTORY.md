<!-- file version 2.2.0-dev.1 -->
# 📜 How the kit appeared and why it is the way it is

English | [Русский](../ru/HISTORY.md)

## 🌱 How it began

I got three projects: weak tests, so-so coverage. It seemed a quick job - sit down with Claude and add the missing ones.

But already on the first project Claude kept turning the wrong way:
- 📈 it added tests where coverage is easy to raise, not where it matters;
- ✏️ it rewrote good tests "to make them better";
- 🩹 it fixed the code when a test found a bug - and the bug disappeared without a trace.

🔁 I corrected it, we agreed, and with a new session everything had to be explained from scratch.

💡 It became clear: what is needed is not one more conversation but rules that can be taken and applied to any project. I
wrote them on one project and checked them on another right away: the second one quickly showed where the rules could be
read two ways.

🚀 **The idea** - to do it well, with clear reporting and without a human taking part: you give the rules - AI writes the
tests itself, and the human sees what is done.

## 🧪 Version 1.0 - backend tests and the quality measurement

- **Backend test rules** - what tests should be like, and the order of work: steps, plans, documents.
- **Quality measurement.** More tests does not yet mean better tests. The 16 quality criteria appeared, errors in a copy
  of the code (do the tests catch them) and reverting the fixes of past bugs.
- **A project of its own.** The rules grew from a folder in my settings into a separate repository.
- **Russian → English.** We write in Russian, projects and AI work in English: the Russian text is the source, the
  English one is the release.

## 🧩 Version 2.0 - other test kinds and templates

**Why.** E2e and frontend tests were needed, and it became clear: they need the same things. The order of work, the
quality method and the documents of all kinds are alike in many ways, sometimes word for word. Three copies of one text
mean making every change three times and forgetting it somewhere.

**Templates.** The rules were rewritten into Jinja2 templates - the `.j2` files in `src/`
([kit structure](KIT-STRUCTURE.md)):
- **the common part - once:** `_test-flow.md.j2` - the order of work for all kinds, with blocks that differ between the
  kinds;
- **a kind has only its own:** `<kind>-test-flow.md.j2` takes the common template and fills in its blocks (**example:**
  the steps, how to measure coverage);
- **values - in one file:** `src/vars.toml` - coverage norms, document paths, the size of a plan;
- **`.j2` - only where there is something to fill in;** the rest is a plain `.md`.

**Build** - `/ai-build compile`: from the templates - the finished files of each kind in `build/`, in Russian. The marks
in them show where a piece of text came from: from the common template, from the template of the kind or from
`vars.toml`. Then - `/ai-build release`: the English release in `release/`.

**What the templates gave:**
- a change in the common part - in all kinds at once;
- a new test kind - only its own blocks and a line in `vars.toml`;
- the kinds do not drift apart: one and the same text cannot become different.

**Also in 2.0:**
- **Install** - a skill puts the kit into a project and fills in the project's values. The project has a full copy, it does
  not refer to the kit.
- **Works and documents** - the main file, work folders, plans, reports: a new session goes on from the same place.

## 📦 Version 2.1 - anyone can install it

**Why.** The kit is open, but only someone who already knew how it is built could install it.

**What changed:**
- **A plugin** - Claude Code downloads the kit itself, the repository is not needed.
- **A quick start** - ready commands in the README: copy and run.
- **Two new rules for the backend** - other people's data is not seen, and when two people save at once, nothing is lost.
  Ordinary tests miss such bugs.

## ⚙️ Version 2.1.1 - the scripts are not silent

**Why.** A script counted the tests, lost 46 of 3738 - and said nothing.

**What changed:**
- **A script says what it could not do,** AI fixes it and runs it again.
- **A link to the translation** - in every document.

## 🧠 Version 2.2 - the freedom of AI and reworked permissions

**Why.**
- In places the kit did not set a goal but gave orders. **Example:** "bring back every past bug from git" - even if the
  history there is no good.
- In the evening I started the work and left. AI needed a command: the project allows it, but the company wants a
  question about it. It asked - and stood until the morning: there was nobody to answer.

**What changed:**
- **The goal is firm, the way is free.** The kit says what the result must be, and how to get there AI decides itself.
  It knows a better way - it does it its own way and writes what came out. Only the human changes the goals and the bans.
- **The permissions are reworked** - now everything is in one file. AI checks them itself before the human leaves, asks
  about everything at once and says when you can go.
- **Not allowed - it does not stand still:** it looks for another way, no worse. There is none - it leaves it until the
  morning and does the rest.
- **A check after every plan** - whether the new tests catch errors. Before, weak tests were seen only at the very end.
- **A report** - `/tests-report`: what is needed from the human, what is done, what is left.
