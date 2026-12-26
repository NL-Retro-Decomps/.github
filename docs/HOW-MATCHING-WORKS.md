# How matching works

A matching decompilation is source code that compiles to exactly the same machine code as the original program. We don't have the original source, so we write it again, one function at a time.

## The loop

1. Pick a function in the original program and read its disassembly.
2. Write C or C++ that does the same.
3. Compile it with the compiler and options the original developers used.
4. Compare the result with the original, instruction by instruction.
5. Change the source and compare again, until nothing differs.

The hard part is usually the last few instructions. The code already does the right thing, but the compiler chose another register or another order. A different loop, an extra variable or another order of statements can fix that.

## Why the exact bytes?

It leaves little room for argument. "This behaves the same" is hard to prove, but anyone with the same game and compiler can check that the bytes are equal. It does not prove that the names or comments are the original ones: those are not in the machine code.

## Per game

| Game | Compiler | Compared with |
|---|---|---|
| Grachten Racer | Visual C++ 6.0 SP4 | reccmp |
| A2 Racer II | Visual C++ 5.0 | our own object file comparison |
| RedCat's Razende Rekenrace | Watcom C/C++ 10.5 | our own object file comparison |
| Vakantie Racer | Visual C++ 6.0 SP3 and Delphi 5 | reccmp, and our own comparison for Delphi |
| Battery Check | Visual C++ 5.0 SP3 | our own object file comparison |

In each repository, `tools/check.sh` runs the comparison, `docs/MATCHING.md` describes the workflow and `docs/COMPILER.md` lists what we know about the compiler. Repositories that have not moved to the [standard layout](../STANDARD.md) yet have these in other places; their README says where.

New to assembly? Grachten Racer has [a worked example](https://github.com/NL-Retro-Decomps/grachtenracer/blob/main/docs/EXAMPLE.md) and [a list of guides and videos](https://github.com/NL-Retro-Decomps/grachtenracer/blob/main/docs/LEARN.md).
