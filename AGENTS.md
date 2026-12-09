# moe-reports

A method for turning a frontier-model technical report into an illustrated Chinese popular-science memoir told by the model itself, plus the books made with it.

**Asked to make a book from a report? Follow `skills/moe-report/SKILL.md`.** It walks the user through the decisions and you through the rest. Read `README.md` for what the repository is and `method/README.md` for the method behind the skill.

## Where things are

- `skills/moe-report/`: the skill an agent follows to make a new book with a user, or to translate one (`SKILL.md`; candidate examples and the translation method in `references/`).
- `method/`: how a book is made (`README.md`), designing the cast (`world-building.md`), the editor's reading checklist (`checks.md`). Book-neutral; examples cite the first book.
- `templates/`: starting files for a new book (chapter page, `book.css`, outline, world sheet, `plan.md` for decisions and progress, `social.html` for post images, image prompt, writer brief; `fonts/` holds the font licences that `build.py fonts` copies into each book).
- `tools/`: `build.py <book-dir> <command>` (see its docstring: card citations with report pages, link-preview tags, font subsets, glossary sync from `world.md`, bound book `index.html`, offline single file, post images, art conversion and cutout, avatar crops, screenshots), `doctor.sh` (environment check), `fetch-fonts.sh`, `fetch-report.sh <book-dir> <pdf-url>`. `tools/fonts-src/` is local and ignored.
- `books/<name>/`: one book; a translation sits in a language subfolder (`books/minimax-m4/en/`) with its own chapters, `world.md`, `source.json` (`"lang"`) and fonts, using the pictures one level up. Chapter pages (`00.html` …), `book.css`, `assets/`, `fonts/` (subsets plus their OFL texts), `source.json` (report URL, site URL, description), `social.html` (post images), `share.png` (link-preview image), `book.md` (the book as labelled plain text for agents, written by `build.py book`; never edit by hand), `outline.md` (chapter plan and the facts each chapter may use, with report section numbers), `world.md` (glossary and cast), `production/prompts/`. `production/out/`, `shots/` and `source/` are local and ignored.
- `llms.txt`: the site's pointer for agents to each book's `book.md`, rewritten by `build.py book`.
- `docs/decisions.md`: design decisions and their reasons.

## Rules

- Content follows the report. Every factual statement must trace to a report section; numbers are the publisher's self-reported figures. Interpretations are marked as the narrator's and noted in the card.
- Main text stays at the "aha" level; mechanisms, numbers and report details go into folded cards (`method/README.md`, sweet spot).
- Run the `method/checks.md` read before handing a chapter over. Rewrite flawed passages as whole blocks.
- After any text change, regenerate citations (`build.py <book> cite`), rebuild the font subsets (`fonts`), rebind the book (`book`, which regenerates `index.html`; never edit it by hand) and check the page in a browser screenshot (`shots`).
- Keep the method book-neutral: anything specific to one report or one cast lives under that book's directory.
- Keep the repository publishable: no private notes, no process transcripts, no redistributed report text. Process belongs in git history, not in files.
