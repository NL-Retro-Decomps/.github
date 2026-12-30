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

**Claiming is optional.** On a game's website you can claim a function to show that you are working on it. You don't have to: a pull request for a function that you didn't claim, or that somebody else claimed, counts just the same.

A maintainer reviews it. If you're unsure about something, write that in the description. A question or a half-finished idea is fine.

## Using AI

We encourage it. An assistant can explain assembly, try variations and write code with you, also if you are new to this. Each game repository has an `AGENTS.md` with instructions for it.

You are responsible for everything you submit, as if you had written it yourself. So before you open a pull request:

- run the checks yourself and read the result;
- read the whole change, and make sure you can explain it to a reviewer;
- remove what doesn't belong: comments that repeat the code, unrelated rewrites, and long descriptions that say little.

**Say that AI helped** in the pull request when it wrote or shaped a real part of the code or text. The same goes for issues and comments, and check those before you post them too. You don't have to mention autocomplete, spelling or translation.

**Give an AI service only what it needs.** The disassembly of the function you are working on is fine. Don't upload whole executables, disc images, game assets or the original compiler to an online service.

**Agents that work on their own** need a maintainer's permission first. That means any agent that opens pull requests or issues, or comments, without a person checking each one. Its account has to say that it is automated and who runs it, and that person answers for what it does.

### What we call slop

- Unchecked or invented work: matches, addresses or test results that nobody saw, or code you can't explain.
- Bloat: far more text or code than the change needs, or a pull request too big to review.
- Bulk: many similar pull requests, issues or comments at once, without asking first.

A maintainer may close slop without a full review, and will tell you why. Fix it and you are welcome to try again. If it keeps happening, we limit how many pull requests you can have open, and after that we block the account. Faking results on purpose is a matter for the [code of conduct](https://github.com/NL-Retro-Decomps/.github/blob/main/CODE_OF_CONDUCT.md) straight away.

## License

By opening a pull request you agree that your contribution is published under the license of that repository.
