<div align="center">

<img src="./banner.png" width="100%" alt="NL Retro Decomps: Dutch PC games from the CD-ROM years, rebuilt byte for byte">

[retrodecomps.nl](https://retrodecomps.nl) · [Status](https://status.retrodecomps.nl) · [How matching works](https://github.com/NL-Retro-Decomps/.github/blob/main/docs/HOW-MATCHING-WORKS.md) · [Contributing](https://github.com/NL-Retro-Decomps/.github/blob/main/CONTRIBUTING.md) · [Repo standard](https://github.com/NL-Retro-Decomps/.github/blob/main/STANDARD.md)

</div>

> [!IMPORTANT]
> **You need your own copy of a game.** Our repositories contain no game files.

Dutch PC games from the CD-ROM years, taken apart and rebuilt by fans. We rewrite the source code of these games until it compiles to the same machine code as the original, and build ports for Linux, Windows, and the browser where we can.

## Games

| Game | Original | Play | Progress | Source |
|---|---|---|---|---|
| **Grachten Racer** | Davilex, 2000, Windows | [In the browser](https://grachtenracer.retrodecomps.nl/play) | [100% matched](https://grachtenracer.retrodecomps.nl/functions) | [grachtenracer](https://github.com/NL-Retro-Decomps/grachtenracer) |
| **RedCat's Razende Rekenrace** | Davilex, 1996, DOS | [In the browser](https://redcat-rrr.beroports.nl) | [100% matched](https://nl-retro-decomps.github.io/redcat-rrr/progress/RRRPROGRESS.HTML) | [redcat-rrr](https://github.com/NL-Retro-Decomps/redcat-rrr) |
| **Battery Check** | Orange Games, 1998, Windows | [Linux (in progress)](https://github.com/NL-Retro-Decomps/batterycheck/blob/main/port/README.md) | [100% matched](https://nl-retro-decomps.github.io/batterycheck/progress/BATTERYPROGRESS.HTML) | [batterycheck](https://github.com/NL-Retro-Decomps/batterycheck) |
| **A2 Racer II** | Davilex, 1998, Windows | [In the browser](https://a2racer2.beroports.nl) | [Progress](https://nl-retro-decomps.github.io/a2racer2/progress/SPELPROGRESS.HTML) | [a2racer2](https://github.com/NL-Retro-Decomps/a2racer2) |
| **Knight Rider: The Game** | Davilex, 2002, Windows | No port yet | [Progress](https://knightrider.retrodecomps.nl) | [knightrider](https://github.com/NL-Retro-Decomps/knightrider) |
| **Vakantie Racer** | Davilex, 2000, Windows | No port yet | [Progress](https://vakantieracer.retrodecomps.nl) | [vakantieracer](https://github.com/NL-Retro-Decomps/vakantieracer) |

Each repository's README has the exact function counts and setup instructions for that game.

## How our projects fit together

```mermaid
flowchart LR
    GAMES["Game repos (C, C++, Delphi)"]
    RECCMP["reccmp (instruction comparison)"]
    GRIND["grind-machine (permuter server)"]
    WEB["decomp-web (progress & scoreboards)"]
    PORTS["Native & WebAssembly ports"]

    GAMES --> RECCMP --> WEB
    GAMES --> GRIND
    GAMES --> PORTS
```

## Helping out

You don't have to know assembly. Testing a port on your computer, reporting what differs from the original and giving unnamed code a clear name all help. If you do want to match functions, [How matching works](https://github.com/NL-Retro-Decomps/.github/blob/main/docs/HOW-MATCHING-WORKS.md) explains the idea.

Pick a game and open its `CONTRIBUTING.md`, or read the [general guide](https://github.com/NL-Retro-Decomps/.github/blob/main/CONTRIBUTING.md) first. The game repositories share [one layout](https://github.com/NL-Retro-Decomps/.github/blob/main/STANDARD.md), so what you learn in one applies to the others.

## Tooling & infrastructure

- [decomp-web](https://github.com/NL-Retro-Decomps/decomp-web) runs the progress websites and contributor scoreboards.
- [reccmp](https://github.com/NL-Retro-Decomps/reccmp) is our fork of the tool that compares a rebuilt executable with the original.
- [grind-machine](https://github.com/NL-Retro-Decomps/grind-machine) runs shared `decomp-permuter` jobs across projects.
- [decomp-mcp](https://github.com/NL-Retro-Decomps/decomp-mcp) lets AI assistants work with a `decomp.me` server.
- [status](https://github.com/NL-Retro-Decomps/status) records the uptime of our sites at [status.retrodecomps.nl](https://status.retrodecomps.nl).

These are fan projects, not affiliated with Davilex, Orange Games, Universal or their successors. The games remain the property of their rights holders.
