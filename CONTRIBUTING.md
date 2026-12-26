# Contributing to NL Retro Decomps

This guide covers what is the same in every repository. If a repository has its own `CONTRIBUTING.md`, read that too: it has the setup for that game, and it wins where the two differ.

## Ways to help

- **Test a port.** Play it, and open an issue when something differs from the original or doesn't work on your computer.
- **Work on a port.** Each game's `docs/PLAN.md` or open issues list what is left.
- **Match functions.** Rewrite a function until it compiles to the original's bytes. [How matching works](https://github.com/NL-Retro-Decomps/.github/blob/main/docs/HOW-MATCHING-WORKS.md) explains it.
- **Name and explain code.** Many names are our own guesses. Better ones, with a reason, are welcome.

## Rules that always apply

1. **No game or compiler files.** Never commit executables, disc images, extracted game data or the original compiler, and don't attach them to issues. Don't post links to downloads either.
2. **No original bytes in the source.** Don't paste the original machine code as inline assembly or as data. It would match without decompiling anything. Code that was assembly in the original may stay assembly where the repository's `docs/MATCHING.md` says so.
3. **Only claim what you have checked.** A function matches when the repository's comparison tool says so. In research notes, say how sure you are and what the finding rests on.
4. **Mark doubtful names.** Don't present a name we made up as the original one.

## Pull requests

1. Fork the repository and start a branch from an up-to-date `main`.
2. Keep the change small: one class, a few related functions or one fix.
3. Run `tools/check.sh` if you changed decompiled code, or build the port if you changed the port.
4. Open the pull request against `main` and say what you changed and how you checked it.

A maintainer reviews it. If you're unsure about something, write that in the description. A question or a half-finished idea is fine.

## Working with an AI assistant

AI assistants are welcome. Each game repository has an `AGENTS.md` with instructions for them. You stay responsible for the result: run the checks yourself, say in the pull request that an assistant helped, and be ready to answer questions about the change.

## License

By opening a pull request you agree that your contribution is published under the license of that repository.
