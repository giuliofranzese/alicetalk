# CLAUDE.md

Quarto reveal.js talk on the usage of ALICE (in-context, zero-shot
mutual-information estimation) for a neuroscience lab. Source:
`Presentation/presentation.qmd`.

## Audience

The host lab works on brain-machine interfaces and spinal cord injury
recovery; the organizer works on cell cultures in a collaboration with another
lab. Listeners are experimental neuroscientists. Keep the math to what is
needed to use the tool, and tie every claim to a concrete recording scenario.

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

- Mark clearly which results are published in the paper and which slides are
  proposals for the host lab's data. Proposals have not been run.
- Figures are copied into `Presentation/figures/`; keep the paper filename so
  the provenance stays traceable.
- Render with `quarto render Presentation/presentation.qmd`. On this Windows
  machine Quarto is at `~/AppData/Local/Programs/Quarto/bin/quarto.exe`.
- Rendered HTML is gitignored.
