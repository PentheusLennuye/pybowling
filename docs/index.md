---
date: 2026-12-01
tags: [python, documentation]
author: George Cummings
title: PyBowling Example for Development in Other Languages
---

## Description

Use the Python coding inside as pseudocode when learning another
computer language.

## Licence

The code and documentation is licensed under the Apache 2.0 licence.
See [LICENCE](LICENCE).

## Project layout

```text
.
├── CHANGELOG.md            A description of changes per version
├── docs                    Project documentation, in mkdocs format
├── Makefile                Automated tasks like environment setup,
│                           linting, and spellchecking
├── mkdocs.yml              The configuration file for the docs/ directory
├── poetry.lock
├── pyproject.toml
├── scripts                 Environment support files
│   ├── githooks
│   ├── githook_setup.sh
│   ├── version_control.sh
├── src
│   ├── pybowling           This project
│   ├── data                Supporting files such as json, text, toml, etc.
│   └── examples            How to use the code
└── tests
    ├── features            ATDD tests
    ├── functional          BDD tests
    └── unit                Unit tests
```

## Development

See [Contributing](content/development.md)
