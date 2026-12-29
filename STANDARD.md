# Repository standard

A contributor who knows one of our game repositories should find their way in the others. This page says what is the same everywhere. `scripts/check_standard.py` checks most of it every week, using the lists in `standard.toml`. When you change a rule, change both.

## Which repositories

| Kind | Repositories | What applies |
|---|---|---|
| Game | `grachtenracer`, `a2racer2`, `redcat-rrr`, `vakantieracer`, `batterycheck`, `knightrider` | Everything on this page |
| Tool | `decomp-mcp` | Only [Tool repositories](#tool-repositories) |
| Exempt | `status`, `reccmp`, `.github` | Nothing. Upptime generates `status`, and `reccmp` follows its upstream |

Name a game repository after the game, in lower case, without a suffix such as `-re` or `-decomp`.

## Files and folders

```text
README.md  CONTRIBUTING.md  AGENTS.md  CLAUDE.md  LICENSE  NOTICE.md
src/                the matching decompilation
port/               the port, with its own README.md
  play.sh           build and run the port
tools/
  setup.sh          check what is installed, and the checksum of the game
  check.sh          build, compare with the original, print the progress
data/               function lists and other tables the tools read
docs/
  MATCHING.md       the workflow for matching a function
  COMPILER.md       compiler, options, and what we learned about its output
  PLAN.md           where the project stands and what is next
  research/         discoveries, hypotheses, open questions (if used)
  reference/        file formats, architecture, running the original (if used)
  progress/         generated progress pages (if used)
.github/CODEOWNERS
```

- These are the only Markdown files in the root. Other documents go in `docs/`, and more of them are fine.
- `CLAUDE.md` starts with `@AGENTS.md`, so all assistants read the same instructions.
- Work queues, session notes and agent run logs don't belong in the repository. Open work goes in issues, and lasting knowledge in `docs/`.
- A game without a port has only `port/README.md`, which says so. `skip` in `standard.toml` lists what a repository leaves out, and why.
- The scripts take the same names everywhere, but each wraps whatever its game needs.
- Everything is in English. Names from the game stay as they are.

## README

Sections in this order. Others may come in between.

```markdown
# <Game>

<One paragraph: what the game is, and what this repository does with it.>

<!-- status -->
| Matching | Port | Progress |
|---|---|---|
| <x of y functions, z%> | [Play in the browser](<url>) | [All functions](<url>) |
<!-- /status -->

**The game is not included.** You need your own copy.

## Play
## Matching decompilation
## Setup
## Layout
## Contributing
## Credits
## License
```

Say in the License section that the license covers our code and notes, not the game, and credit the source of the box cover.

## License

GPL-3.0-or-later with the attribution term in `NOTICE.md` for game repositories, and MIT for tool repositories. Third-party parts such as fonts keep their own license, with the text next to them. Before you change the license of a repository, check for copied code and ask every contributor whose code is in it.

## CI

- Build the port for Linux and the web on GitHub's own runners.
- Lint the source: no inline assembly where the game had none, and no game files.
- Checking matches needs the game and the original compiler, which we can't put on a public runner. Grachten Racer does it on its own server. In the other repositories a maintainer runs `tools/check.sh` before merging.

## GitHub settings

- `main` changes only through pull requests, for owners too. No force pushes, and `main` can't be deleted.
- Repository admins may bypass the review, but only on a pull request.
- Merged branches are deleted automatically. The wiki is off, issues are on.
- `.github/CODEOWNERS` covers at least `.github/`, `tools/` and `data/`.
- The description follows this form: `Matching decompilation of <Game> (<developer>, <year>, <platform>), with a port to Linux and the browser. Needs your own copy of the game.` Leave out the port when there is none.
- The website field links to the playable port, the project's site or the progress page.
- Topics and labels: at least those in `standard.toml`.

Grachten Racer adds a merge queue, a pull request guard and automatic approval, because it gets many more pull requests.

## Tool repositories

`README.md` with the sections Setup, Usage and License, an MIT `LICENSE`, a description, the topics in `standard.toml`, and the wiki off.

## Adding a game

1. Create the repository with the files above.
2. Add it to `standard.toml` with `adopted = false`.
3. Run `python3 -I scripts/check_standard.py <name>` until it reports nothing.
4. Set `adopted = true`. From then on the weekly check fails when the repository drifts.
5. Add the game to `profile/README.md`, `docs/HOW-MATCHING-WORKS.md` and retrodecomps.nl.
