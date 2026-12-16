---
name: organic-synthesis-report
description: Write a Korean organic-synthesis planning report from an already completed experiment folder containing route, condition, yield, DRFP, EPI Suite, and MOPAC outputs. Do not create or rerun experiments.
metadata:
  short-description: Generate a reproducible Korean synthesis report from experiment outputs
---

# Synthesis report from experiment outputs

Use this skill only when the user asks for a report from an existing experiment folder. The skill does not run AiZynthFinder, SynthEx, ASKCOS, Parrot, rxn_yields, DRFP, EPI Suite, or MOPAC, and it does not create experiment results. It reads existing files, reports missing outputs transparently, and writes a DOCX report (and PDF when conversion is available).

## Input

Use the experiment folder supplied by the user. If no path is supplied, use the repository's bundled `experiment/` folder. Read the files listed in [references/experiment-schema.md](references/experiment-schema.md). Never invent missing model outputs or experimental yields.

## Required report behavior

- Write in Korean, within 10 pages unless the user requests another limit.
- Use connected prose. End sentences with natural prose endings such as `~한다`, `~하였다`, or `~이다`; do not write section content as noun-ending fragments.
- Use one accent color throughout the report in addition to black. The default accent is dark blue `#1F4E79`.
- Include molecular structure images and a reaction figure showing each step as `A + B → C`; do not present the main synthesis route only as a table.
- Explain that AiZynthFinder outputs were standardized from retrosynthesis `product>>precursors` to forward `reactants>>product` before downstream models were used.
- Clearly separate model-native outputs from project-defined interpretation and scoring.
- Inspect all matching artifacts before drafting. If a DRFP similarity artifact or EPI Suite export exists, it must be reported with its input, reference-set definition, calculated values, and interpretation; it must not be summarized merely as “additional analysis needed.”
- Treat ASKCOS and Parrot raw scores as non-comparable. Compare their top-k conditions by exact match, chemical-family match, or functional-role match, and report alternatives rather than forcing one condition.
- Treat EPI Suite as a separate Korean handling discussion, not as a primary route-selection score or definitive reaction-impossibility classifier. The report may explain the property results in connected prose rather than forcing categorical labels. A boiling point below reaction temperature is a volatility/reflux warning, not automatic route deletion. In the final route recommendation, append practical cautions such as the need for closed ventilation, low-temperature addition, volatility-loss control, or solid dissolution checks.
- Treat MOPAC as electronic-structure support, not as a yield predictor. Report SCF/geometry convergence and the calculated quantities with their interpretation.
- Treat DRFP as a reaction fingerprint and reference-space applicability analysis, not as a standalone yield model. Explain Tanimoto comparison as reaction-fingerprint comparison.
- For DRFP, distinguish fingerprint active-bit counts from reference similarity. Use `*_drfp_similarity.json` when present and report the reference-set size, top-1 similarity, and top-k mean similarity.
- For EPI Suite, read any exported TXT/CSV/JSON/HTML or clearly named result artifact in the experiment folder. Report MP, BP, vapor pressure, water solubility, logKow, or other available properties with units and state the actual input SMILES. If no EPI Suite artifact exists, state that execution was unavailable and do not substitute RDKit, PubChem, or another estimator as EPI Suite output.
- Keep EPI handling discussion separate from route selection. Only an explicitly uncontrollable process hazard may create a hold flag; ordinary volatility, melting-point, or solubility observations remain explanatory annotations and do not automatically delete a route. The conclusion should recommend the best-supported route first and then explain the relevant material-handling precautions in the same prose paragraph.
- Apply hard gates before soft scoring. A fatal parsing failure or MOPAC SCF failure is removed or placed on hold; ordinary uncertainty is reported as a warning or soft penalty.
- Use route-level geometric mean for sequential predicted yields. Present the proposed weighted score as a project-defined ranking rule, never as an official score from any upstream model.
- If SynthEx was not run, include one sentence explaining the actual reason, such as missing Gemini API credentials or unavailable runtime assets.

## Required sections

Use the user's requested order: workflow and scoring, target selection, route proposal, reaction standardization, condition prediction and consolidation, EPI Suite assessment, rxn_yields, DRFP, MOPAC, hard gates, and soft scoring/Pareto comparison. Finish with a concise conclusion that identifies one highest-priority route only when the available evidence supports that choice; otherwise label the result as provisional.

## Reproducibility

Record the experiment path, filenames used, model names, available run status, standardized reaction SMILES, and any missing or failed tools. Link or cite local artifacts in the document where practical. Do not silently replace a failed model with a literature route.

## Reference

Read [references/experiment-schema.md](references/experiment-schema.md) before drafting. Use [scripts/build_report.py](scripts/build_report.py) when it is present and appropriate; patch it for the actual experiment path rather than recreating the report workflow from scratch.

## Layout and publishing preferences

- Use a compact two-row or U-shaped workflow figure when a single row is too wide. Give each node a bold, slightly larger Korean main label and a smaller Korean summary phrase below it.
- Optimize table column widths to minimize unused margins and excessive line wrapping. Bold the first category/index column and other important values or conclusions in tables and prose.
- Keep titles and section headings bold and readable, with moderate size differences. Prefer a single-line title when the page width permits.
- Publish exactly one final report at `report/propranolol_synthesis_report.docx`; remove superseded or `Revised`-suffixed report files before publishing.

## Expanded analysis and figure requirements

- Treat the final DOCX as a reusable example report rather than a compound-specific title page; do not put a target compound name in the report title.
- Store all report figures under `report/figure/` and load them from there in the DOCX. Number captions sequentially as `Figure 1. ...`, `Figure 2. ...`, and so on.
- Put the workflow figure immediately below the workflow/scoring section heading. Use a compact one-row layout for six nodes or a clean two-row/U-shaped layout with connectors aligned to node edge centers; do not allow clipping or large empty box padding.
- Include a detailed reaction figure and table with reaction SMILES, material names, inventory/source status, AiZynthFinder policy probability when available, and a cautious reaction-type interpretation. Explain that policy probability is not yield.
- Before reporting any model output, briefly explain its input, computation or comparison concept, output meaning, and limitations. For ASKCOS and Parrot, report their separate raw candidates and compare functional roles or chemical families without adding raw scores.
- For EPI Suite, describe the output as material-specific handling precautions. Separate BP, MP, VP, solubility and handling columns rather than compressing all values into one cell.
- For rxn_yields, explain reaction input, predicted-yield output, sequential geometric mean, and why predictions are screening evidence rather than measured yields. For DRFP, explain fingerprint generation, reference-reaction comparison, active-bit counts, Tanimoto similarity, and how similarity informs applicability rather than yield.
- Increase body text size where possible while remaining within ten pages, and keep table margins compact with bold category columns and key values.
- Match the table reference style: use compact cell margins, keep the first category column narrow, allocate remaining width to explanatory columns, and avoid using half the page width for short index labels such as step numbers. Keep column alignment and internal padding visually consistent.
- Integrate revisions into the existing numbered sections rather than appending a separate correction section at the end. Rebuild the example report from the current skill instructions when the section structure has changed.
- Use ordinary indented body paragraphs for subsection labels such as step-specific condition comparisons and DRFP top-5 results. Apply bold and the accent color at body-text size; do not use a heading/list style that introduces square bullets or unwanted numbering.
- For ASKCOS and Parrot, place separate step-by-step side-by-side comparison tables under the condition section, followed by functional-role and chemical-family interpretation. Preserve the model-native candidate fields and do not combine raw scores.
- For DRFP, show each top-5 Tanimoto value and reference yield before the top-5 mean. Explicitly warn when the similarity values are low and distinguish applicability evidence from yield prediction.
- Define MOPAC table fields in a dedicated definition column and explain SCF field achieved, Job ended normally, and Heat of formation stationary in Korean. Do not convert MOPAC values into yields.
- Explain hard-gate failure classes explicitly: SMILES parsing failure, no-op reaction, and MOPAC SCF failure are fatal; ordinary EPI Suite volatility, melting-point, and solubility warnings remain handling annotations.
- End the report with a research-significance paragraph, a compact final-analysis summary table, and a reproducibility table listing every tool/model, purpose, input format, output format, repository path, performance, and execution failures or limitations.
- Include inventory or stock-source information only when the experiment artifacts explicitly record it. If inventory status, supplier, or database provenance is absent or ambiguous, omit the inventory field and do not infer ZINC, supplier, or purchase availability.
- Do not generate a new PNG for the final summary table during each report build. Reuse the PNG files already stored under `report/figure/`; report-generation scripts should load those saved figures rather than recreating or replacing them.
