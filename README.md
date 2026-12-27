# Counting gravity waves in a prismatic tank

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal proposers (50% each including supervision and computing resources).

[21-page note](proof.pdf) · [Markdown](proof.md) · [Technical checks](trace.jsonl)

Section 2 proposes a specific all-acute-angle coefficient and a power remainder in the actual unsmoothed counting function. The cross-section perpendicular to the prism axis is triangular; the free surface is rectangular. The question of extending the exceptional-angle calculations was raised by [Mayrand, Senécal and St-Amant](https://arxiv.org/abs/2007.15160v1), §5.2. Their edge and surface waves are used with attribution. The proposed integral with the error bound for arbitrary acute angles is not stated there.

The argument in §§4–16 is submitted for review. With both angles of the form π/(2q) for integers q ≥ 2, it fixes the spectral threshold, exhausts the negative levels of a single planar operator by a count using [Levitin et al., Thm 1.1](https://arxiv.org/abs/1709.01891v5), and bounds the lattice error. This gives the two-term result of Conjecture 1.9 in [1] in that setting. We do not use or claim their stronger exponential matching of ordered spectral sequences in Conjecture 1.11. Sections 17–19 give an independent local calculation suggesting the general formula and a coarse comparison. They leave (2) open in general.

## Reproducing the checks

Use Python 3 with NumPy, SciPy, mpmath and assertions enabled. The PDF uses Pandoc, TeX Live and the packages listed in layout.tex.

```sh
python3 -B wedges.py
OPENBLAS_NUM_THREADS=3 python3 -B ritz.py
OPENBLAS_NUM_THREADS=1 python3 -B continuous.py
pandoc proof.md -o proof.pdf -H layout.tex --pdf-engine=pdflatex -V geometry:margin=1.15in -V papersize:a4 -V fontsize=12pt -V colorlinks=true -V fontfamily=newtxtext
```

- **wedges.py** checks the reflected fields in Cartesian coordinates, tests a reversed reflection sign, and checks the phase, trigonometric sums and counting offset. At 40 and 80 digits expect 55 surface fields, 41 edge or threshold fields and 176 parity pairs each.
- **ritz.py** independently builds mass-orthonormal trial spaces in the physical triangle. Columns are degree, q, r, number of negative levels, prism count, first two terms of (2) and maximum absolute level discrepancy for special angles. The last row for each degree is outside that family. Compare §20. The cutoff in this finite diagnostic excludes values within 10⁻⁸ of zero on the negative side. No such cutoff is used in the theorem.
- **continuous.py** compares the hyperbolic integral with two truncations of a radial heat calculation at five angles, then checks 29 finite sums. Rounding, basis approximation and heat truncation are not rigorously controlled by these programs. Neither the wedge calculation nor agreement on finite samples proves the general sharp count.

The 14 JSONL entries are selected timestamped excerpts. Paper text extracts marked d27vbp0 and d27vbp1 come from [1] and [2] in §21. Literature and overlap checks included Physics Commons, arXiv, Crossref, OpenAlex and DataCite for sloshing spectra, Steklov asymptotics, edge waves, Robin corners and triangular prisms. Not all searches returned data; the search was not exhaustive.

Tools: OpenAI Codex (gpt-6.3-astra xhigh) for literature, derivation, coding, verification and writing; Python, NumPy, SciPy, mpmath, Ruff, Pandoc, TeX Live, Poppler, ImageMagick, Git, GitHub CLI, curl, arXiv, OpenAlex, Crossref, DataCite and NIST DLMF. Original text and data: CC BY 4.0. Code: Apache-2.0.
