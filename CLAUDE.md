# CLAUDE.md

Quarto reveal.js talk on ALICE (in-context, zero-shot mutual-information
estimation). Source: `Presentation/presentation.qmd`.

This is the `musecomtalk` branch: the technical version of the talk. The
neuroscience version lives on `main`.

## Audience

A technical audience (machine learning, information theory, communications),
with no biology background. The talk focuses on the methodology, the
architecture, and the results on benchmarks. The motivation slide for
experimental labs and the three applications (mouse visual cortex, single-cell
signaling, DNA promoters) are backup slides after the conclusions: keep them
there, and keep biology out of the main part.

## References (submodules, do not edit)

- `references/paper-fminfo`: the ALICE paper. Content in `iclr/content/`,
  figures in `iclr/figures/`. Every number quoted in the talk comes from
  there; check it against the `.tex` before changing a slide.
- `references/Cajal`: Cajal 2026 lectures. `Presentation/presentation.qmd` is
  the style template (YAML header, MathJax macros, `.bio-conclusion` boxes,
  column layouts).

The public API shown in the code slides is `eurecom-probai/alice`
(`load_model`, `estimate_mi_fast`). Check its README before editing snippets.

## Conventions

- Every result shown is published in the paper. Do not add unpublished numbers.
- Figures are copied into `Presentation/figures/`; keep the paper filename so
  the provenance stays traceable.
- Render with `quarto render Presentation/presentation.qmd`. On this Windows
  machine Quarto is at `~/AppData/Local/Programs/Quarto/bin/quarto.exe`.
- Rendered HTML is gitignored.
