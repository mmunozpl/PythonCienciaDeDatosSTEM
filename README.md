# Data Science for Future Scientists

🇬🇧 English · 🇪🇸 [Español](LEEME.md)

**Manuel Muñoz Plá**

[![Cite](https://img.shields.io/badge/Cite-BibTeX-009e73)](#how-to-cite)

**Youth STEM edition** of *Python for Data Science*, aimed at teenagers
(14–17) starting from zero. Data science told as a **nine-mission campaign**:
you learn Python by analyzing **real music** (Spotify Tracks Dataset), from
firing up the notebook to training a model and protecting your digital
footprint.

Each mission brings **star-rated challenges** (★ essential, ★★ pushes you,
★★★ boss-level), a mission debrief, and the analyst's logbook. The golden
rule throughout the book: **predict before you run**.

This repository holds a **browsable web preview** of the book, the
**runnable notebooks** for each mission, and the **reproducible code** that
generates them. Challenge solutions are not published here: they live in the
**complete work** (print, PDF and EPUB), distributed separately.

> 📘 **Book page** and more of the author's work: [manpla.net/libros/ciencia-datos-futuros-cientificos](https://manpla.net/libros/ciencia-datos-futuros-cientificos/)

## Contents

```
.
├── cuadernos/           # one Jupyter notebook per mission, Colab-ready
├── src/                 # misionNN.py (diffable source for each notebook,
│                        #   jupytext:percent) + the pipeline's generators
├── data/                # the music data the missions use
├── binder/              # reproducible environment for mybinder.org
├── jupytext.toml        # pairs cuadernos/*.ipynb with src/misionNN.py
├── pyproject.toml       # dependencies — `uv sync` for your own machine
├── uv.lock              # exact versions (bit-for-bit reproducibility)
└── requirements.txt     # what Binder uses (mybinder.org needs it this way)
```

The web edition does not live here: it is read on manpla.net, linked below.

## Read the book

The web edition —nine missions, with search and maths— is published on the
author's site:

> https://manpla.net/libros/ciencia-datos-futuros-cientificos/

Every mission is a page of manpla.net, with its own navigation, and has a
button to open its notebook directly in Colab or Binder. This repository holds
the notebooks, the code and the data behind it.

## Practice without installing anything

Each mission has its notebook in `cuadernos/misionNN.ipynb`. The data
downloads itself in the first cell, so these work in the cloud as-is:

- **Google Colab:** open `https://colab.research.google.com/github/mmunozpl/PythonCienciaDeDatosSTEM/blob/main/cuadernos/mision01.ipynb`
  (change the mission number).
- **Binder:** `https://mybinder.org/v2/gh/mmunozpl/PythonCienciaDeDatosSTEM/main?labpath=cuadernos/mision01.ipynb`

**Expected outputs** are collapsed: open them *after* predicting what will
come out, to check whether you got it right.

## Run the code

Each mission also ships a reproducible source in `src/misionNN.py`
([jupytext](https://jupytext.readthedocs.io/) `percent` format: plain text,
diffable in git, and a notebook at the same time). `uv.lock` pins the exact
versions the book was verified against (chapter 1 and mission 1 cover
[uv](https://docs.astral.sh/uv/) in depth):

```bash
uv sync                        # exact uv.lock environment, nothing to activate
uv run python src/mision01.py  # runs the mission end to end, no Jupyter needed
```

Or open it as a notebook and keep it synced with its `.ipynb`:

```bash
uv run jupyter lab src/mision01.py         # jupytext opens it as a notebook
jupytext --sync cuadernos/mision01.ipynb   # after editing either one
```

Without `uv`, with `pip`:

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python3 src/mision01.py
```

## License

© 2026 **Manuel Muñoz Plá**.

| Part | What it is | License |
|---|---|---|
| `src/`, `cuadernos/`, `data/`, `binder/` | Reproducible code, notebooks, data and infrastructure | [MIT](src/LICENSE) — free to use |
| Book text (web edition on manpla.net) | The work itself | [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/) — read and share with attribution; no commercial use or derivative works |

The **complete work** —with all challenge solutions in an appendix— is
published in print, PDF and EPUB, all rights reserved.

The music data in `data/` comes from the *Spotify Tracks Dataset* by
maharshipandya (Hugging Face), published under the BSD license (with CC0
mirrors), and is not covered by this work's license.

## How to cite

If you mention or use this work, please cite it like this (GitHub also
offers a "Cite this repository" button, generated from `CITATION.cff`):

```bibtex
@book{munozpla2026cienciadatosjuvenil,
  author    = {Muñoz Plá, Manuel},
  title     = {Ciencia de Datos para futuros científicos},
  year      = {2026},
  publisher = {qWORD.dev},
  url       = {https://manpla.net/libros/ciencia-datos-futuros-cientificos/}
}
```

---

*Author: Manuel Muñoz Plá.*
