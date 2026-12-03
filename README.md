# alicetalk

Quarto (reveal.js) talk on **ALICE**, the zero-shot mutual-information
estimator.

Branch `musecomtalk`: the technical version, for an audience with no biology
background. It covers the methodology, the architecture, and the benchmark
results; the applications to biological data are backup slides. The version
for a neuroscience lab is on `main`.

## Layout

```
Presentation/
  presentation.qmd     the talk (single source of truth)
  figures/             figures copied from the paper repo
  assets/logo/         title-slide logo
references/            git submodules, read-only source material
  paper-fminfo/        ALICE paper (eurecom-probai/paper-fminfo)
  Cajal/               Cajal 2026 lectures, the template for this deck
```

## Render

```bash
quarto render Presentation/presentation.qmd     # writes Presentation/presentation.html
quarto preview Presentation/presentation.qmd    # live reload while editing
```

Rendered HTML and `*_files/` are gitignored.

## References

Clone with submodules:

```bash
git clone --recurse-submodules https://github.com/giuliofranzese/alicetalk
# or, in an existing clone
git submodule update --init
```

Update a reference to its latest upstream commit with
`git submodule update --remote references/paper-fminfo`.

The public inference code shown in the talk is
[eurecom-probai/alice](https://github.com/eurecom-probai/alice), with the
checkpoint `eurecom-probai/alice-1.0-base` on Hugging Face.

## Paper figures

The `tikz_*.png` figures are compiled from the TikZ sources of the paper:

```bash
python scripts/build_tikz.py references/paper-fminfo/iclr <build dir> <out dir>
```

It needs `pdflatex` and `pdftocairo` (MiKTeX or TeX Live) and does not modify
the paper repository.
