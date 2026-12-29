# Grinding and improving the permuter

All matching-decompilation projects in `NL-Retro-Decomps` share one permuter in `NL-Retro-Decomps/grind-machine` (for both Watcom C and Visual C++ projects). Do not copy or maintain a separate `permute.py` inside a game repository: each game only keeps a `grind.toml` describing its compiler, flags and target(s).

## Running a job

```sh
grind run 0x004db420        # locally
grind submit 0x004db420     # on grindmachine.retrodecomps.nl
grind status                # queue and progress
grind pull                  # fetch results
```

For C projects (Watcom), pass `src/file.c:function_name` instead of an address. For multi-target MSVC projects, pass `target:0xADDR` (or `0xADDR` when unambiguous).

## How to improve the permuter

Every time you close a near-miss by hand with a **general compiler-steering rewrite** that `grind` missed, capture it so future runs on *every* project benefit:

- **What to report:** general syntactic or scheduling rewrites that change register allocation or instruction order without changing meaning (for example: splitting `x = a & b` into `x = a; x &= b`, moving a declaration, introducing or folding a temporary, flipping a branch or ternary, reordering operands).
- **What not to report:** fixes to struct layout, wrong callees, missing inline helpers, or semantic bugs — those belong in the game's source or `docs/COMPILER.md`, not the permuter.

### Where to send it

1. **With access to `NL-Retro-Decomps/grind-machine`:** open an issue using the *Permuter trick* template (or a PR adding the rewrite and a unit test directly).
2. **In a matching PR (contributors and AI assistants):** add a short `### Permuter idea` note to the PR description with the minimal before/after snippet and score impact. The PR itself already provides the exact before/after benchmark.

Every new rewrite is added in Git to `grind-machine`, tested there, and rolled out to the grind machine and all volunteer workers automatically on the next deploy.
