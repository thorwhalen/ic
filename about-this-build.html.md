# About this build

This documentation was built on **2026-12-23 16:18 UTC** from commit a5afd74 on branch main, for **tu 0.0.1** (from pyproject.toml).

#### WARNING
The documentation and the package may be misaligned:

- The documented version (0.0.1) is behind the latest release on PyPI (0.0.6): `pip install tu` gives newer code than these docs describe.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | a5afd74af4f09e5b9e7af8515ad001bfd30547b7 |
| Branch              | main                                     |
| Tags at this commit | none                                     |
| Working tree        | clean                                    |
| Remote              | https://github.com/thorwhalen/tu         |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | thorwhalen/tu                                                                 |
| Run          | 51379434800                                                                   |
| Ref          | refs/heads/main                                                               |
| Event commit | a5afd74af4f09e5b9e7af8515ad001bfd30547b7 (in the history of the built commit) |

## Tools

|          |         |
|----------|---------|
| epythet  | 0.2.28  |
| Sphinx   | 9.1.1   |
| docutils | 0.22.4  |
| Python   | 3.12.16 |

## Configuration as resolved

|               |                                         |
|---------------|-----------------------------------------|
| theme         | auto (Sphinx theme sphinxawesome_theme) |
| accent        | #26569f                                 |
| api_generator | autosummary                             |
| ignore        | tests/, scrap/, examples/               |
| agent_outputs | true                                    |
| aggregates    | md                                      |
| ai_artifacts  | true                                    |

## Package on PyPI

Latest release: 0.0.6, newer than the documented version (0.0.1).

## Reproduce

```bash
git clone https://github.com/thorwhalen/tu && cd tu
git checkout a5afd74af4f09e5b9e7af8515ad001bfd30547b7
pip install "epythet==0.2.28"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).
