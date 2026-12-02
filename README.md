# Name the Final Boss — Canticle of Teeth

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d)
[![Python](https://img.shields.io/badge/python-3.13-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Entry for the [Name the Final Boss](https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d) bounty on make.fun (sponsor Shino, $2 pot, 7 paid places).

## The entry

A program that writes one original name for a video game's final boss to `/output/entry.txt`:

> **Canticle of Teeth**

Three words, nothing else. A sacred song made of something predatory: a ritual, a choir of jaws, a thing that sings as it devours. Epic when said aloud, memorable after one hearing, hinting at scale and menace without explaining itself, and fresh — no dark, shadow, void, lord, king or dragon in sight.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Deterministic by construction: a single constant string, no clock, no randomness, no network. Two runs write byte-identical output (17 characters, no trailing newline).
