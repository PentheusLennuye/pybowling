---
date: 2026-12-01
tags: python
author: George Cummings
---

# PyBowling

Easy Python code used as pseudocode for learning other computer languages.


## Licence

The code and documentation is licensed under the Apache 2.0 licence.
See the LICENCE file in the repository.

## Security

The code security policy, including how to log an issue, is in
SECURITY.md in the repository.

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
│   ├── pybowling.          This project
│   ├── data                Supporting files such as json, text,
│   │                       toml, etc.
│   └── examples            How to use the code
└── tests
    ├── features            ATDD tests
    ├── functional          BDD tests
    └── unit                Unit tests
```

## Development

A Python development environment is encoded within this repository. To
use it, execute:

```bash
make setup
```

### Unit and Functional Tests

```bash
make tests
```

If you want to know why coverage failed, you can run down the details.

```bash
make detail
```

Of course, since you are using test-driven development as a
discipline, you will not need it that much, will you?

### Linting

```bash
make lint
```

### Version Control

If you wish to confirm that you have set your version numbers against
the next-higher branch in your development framework, run the
following:

```bash
make version-control
```

It will run during `git push`, but it will only warn, not fail.

### Committing and Pushing Changes

The prehooks will ensure you have run static checks before pushing to
a repository.
