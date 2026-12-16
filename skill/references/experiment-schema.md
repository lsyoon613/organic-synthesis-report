# Experiment artifact schema

The report writer should inspect an existing experiment folder and use whichever artifacts are present.

Preferred artifacts include:

- `*_standardized_reactions.json` or `.txt`: canonical forward `reactants>>product` steps.
- `*_aizynth*.json`, `*_routes.json`, or `*_synthex*`: route proposals and status.
- `*_askcos*.json`: ASKCOS condition candidates, temperature, and model score.
- `*_parrot*.csv`: Parrot top-k condition candidates and ranking scores.
- `*_rxn_yields*.json`: predicted yield by standardized reaction.
- `*_drfp*.json`: reaction fingerprints, active bits, and similarity results when available.
- `*_drfp_similarity.json`: reference-set size, top-1 similarity, top-k similarity, and nearest reference reactions. This artifact must be preferred over active-bit counts alone.
- EPI Suite exports or manually prepared property JSON/CSV/TXT/HTML files. Only values explicitly produced by EPI Suite may be labeled as EPI Suite results.
- `*.out`, `*.arc`, and `*.mop` from MOPAC, especially final heat of formation, HOMO/LUMO, dipole, gradient, SCF status, and molecular weight.
- Existing PNG/SVG structure or route figures.

When a requested artifact is absent, state that it was unavailable and do not fabricate a value. A failed model run is itself a reproducibility result.
