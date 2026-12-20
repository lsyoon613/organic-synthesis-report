---
name: organic-synthesis-report
description: Generate a Korean, evidence-traceable organic-synthesis report for valsartan from the completed experiment artifacts.
metadata:
  short-description: Build the valsartan synthesis report from stored model and calculation artifacts
---

# Valsartan synthesis report skill

This skill is the source of truth for the report. Update this skill before changing the report generator; the example DOCX files are layout references only and must never supply propranolol data.

## Project scope and target selection

- This is intentionally a valsartan-only project. Do not generalize the target to an arbitrary input compound and do not substitute propranolol or another drug.
- Select valsartan because it is a clinically important angiotensin II receptor blocker whose structure combines a chiral amino-acid-derived center, amide, biphenyl, tetrazole, and carboxylic-acid functionalities. This gives the project several chemically distinct reaction classes and makes route, condition, yield, physical-property, electronic-structure, and 3D-accessibility analyses meaningful in one target.
- The selection rationale must appear in the report before the route results. State that the target was chosen for chemical interpretability and computational-analysis breadth, not because the AI models are expected to reproduce a known commercial process exactly.

## Inputs and output

- Korean is the mandatory language for generated prose, headings, table headers, captions, conclusions, and references. Keep model/software names and compound names in their standard English forms, including AiZynthFinder, ASKCOS, Parrot, rxn_yields, DRFP, EPI Suite, MOPAC, Discovery Studio, valsartan, and propranolol. Keep SMILES unchanged.
- Never generate an English report and translate it afterward as the primary workflow. Compose the report in Korean from the beginning.
- Read `experiment/valsartan/` and its subfolders. Prefer the corrected solved route in `valsartan_standardized_reactions.txt`.
- Use only stored outputs. Never invent yields, conditions, EPI Suite properties, MOPAC values, orbital locations, or Discovery Studio results.
- Generate `report/valsartan_synthesis_report.docx` with `skill/scripts/build_report.py`.
- Before writing, inspect the experiment directory and confirm that the target, standardized route, model outputs, figures, and calculation summaries all refer to valsartan. If a required artifact is missing, write “자료 없음/실행 실패” and explain its effect on interpretation.
- The report is Korean and follows the combined structure of the two supplied example DOCX files: title/summary, workflow, target, route, standardization, conditions, EPI Suite, yields, DRFP, MOPAC, gates/limitations, final interpretation, significance, reproducibility, and references.

## Scientific rules

- Explain that AiZynthFinder retrosynthesis `product>>precursors` was standardized to forward `reactants>>product` before downstream analysis.
- Compare ASKCOS and Parrot by chemical role/family and exact overlap; raw scores are not directly comparable.
- Report sequential rxn_yields using the geometric mean, but call it a project-level predicted route yield, not an experimental yield.
- Treat DRFP as reaction-fingerprint applicability evidence. Report reference size, top-1, and top-5 mean similarity.
- Treat EPI Suite as handling and hazard context, not a route-selection score.
- Treat PM7 MOPAC as electronic-structure support, not a yield predictor. Report convergence, HOMO/LUMO gap, dipole, Mulliken/complex charge observations, gas/COSMO comparison, and the failed TS/IRC attempt transparently. Do not report an activation energy when no verified transition state exists.
- Use the stored Discovery Studio screenshots/composite and corrected reaction figure; do not regenerate or redraw user captures inside the report.
- State limitations whenever a model failed or an interpretation is indirect.

## Execution sequence

1. Read `experiment/valsartan/` and `references/experiment-schema.md`.
2. Use `valsartan_standardized_reactions.txt` as the canonical forward route. Explain the conversion from AiZynthFinder retrosynthesis output before discussing conditions or yields.
3. Collect route proposals, condition candidates, yield predictions, DRFP similarity, EPI Suite properties, MOPAC summaries, and stored route figures.
4. Build the Korean report with `scripts/build_report.py`; run the report-localization step if present in the repository.
5. Check that every number in the report can be traced to an artifact and that the final report remains within the 20-page limit.

## Writing and reproducibility rules

- Write natural Korean prose from the beginning. Do not produce an English report and translate it afterward.
- Use a consistent narrative for every step: predicted transformation → proposed conditions → predicted yield/evidence → uncertainty → practical interpretation.
- Never silently repair a failed model. Report the failure, the available fallback, and whether the failure prevents a firm conclusion.
- Do not merge scores from different models into an invented overall score. ASKCOS, Parrot, rxn_yields, and DRFP have different meanings and score scales.
- Keep the distinction explicit: predicted yield is not experimental yield; EPI Suite is property estimation; MOPAC is electronic-structure support; Discovery Studio is structural visualization.
- End with a balanced conclusion: identify the highest-priority provisional route, list the hard limitations, and state that laboratory validation is required.

## Required figures and tables

Embed the stored workflow figure, corrected three-step reaction figure, and Discovery Studio route composite. Include tables for route SMILES, conditions, predicted yields, DRFP, EPI Suite properties, MOPAC summaries, complex/COSMO comparison, and hard gates/limitations. Keep a single dark-blue accent, readable Korean fonts, and captions.

## Reproducibility

Record filenames, route SMILES, tool status, input/output locations, and the fact that the report was generated by this skill. References must be valsartan/process-chemistry and method references; remove propranolol-only references.
