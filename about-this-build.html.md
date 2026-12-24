# About this build

This documentation was built on **2026-12-24 08:25 UTC** from commit a16e2d1 on branch main, for **tu 0.1.1** (from pyproject.toml).

#### NOTE
Nothing suggests a mismatch: the tree was clean at the commit above, and the documented version is the one on PyPI.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | a16e2d1a99ca5286abd893e58dd2172a7e414bb3 |
| Branch              | main                                     |
| Tags at this commit | 0.1.1                                    |
| Working tree        | clean                                    |
| Remote              | https://github.com/thorwhalen/tu         |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | thorwhalen/tu                                                                 |
| Run          | 51544906519                                                                   |
| Ref          | refs/heads/main                                                               |
| Event commit | e068b44808cae4348b8e4baef01c3b1f1e559af4 (in the history of the built commit) |

## Tools

|          |         |
|----------|---------|
| epythet  | 0.2.32  |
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

Latest release: 0.1.1, the same as the documented version.

## Reproduce

```bash
git clone https://github.com/thorwhalen/tu && cd tu
git checkout a16e2d1a99ca5286abd893e58dd2172a7e414bb3
pip install "epythet==0.2.32"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).
