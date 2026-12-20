---
name: organic-synthesis-report
description: Write a Korean organic-synthesis planning report from an already completed experiment folder containing route, condition, yield, DRFP, EPI Suite, and MOPAC outputs. Do not create or rerun experiments.
metadata:
  short-description: Generate a reproducible Korean synthesis report from experiment outputs
---

# Synthesis report from experiment outputs

Use this skill for reports from an existing experiment folder. It does not invent missing outputs. For a user-requested route regeneration, it may run the repository's explicit recalculation scripts against the recorded route and must record model/environment limitations transparently.

## Input

Use the experiment folder supplied by the user. If no path is supplied, use the repository's bundled `experiment/` folder. When multiple targets exist, prefer a target-specific folder such as `experiment/valsartan/`. Read the files listed in [references/experiment-schema.md](references/experiment-schema.md). Never invent missing model outputs or experimental yields. Discover artifacts by target stem; do not assume propranolol filenames.

For valsartan, `experiment/valsartan/` is the canonical input folder. Preserve the AiZynthFinder ZIP and route JSON as provenance artifacts, and verify that the forward standardized reactions correspond to the selected solved tree before downstream analysis.

## Required report behavior

- Write in Korean. Do not impose a fixed page limit; preserve the evidence and the analysis prose needed to interpret every table. Reduce only genuine repetition and oversized whitespace.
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
- Apply hard gates before the final evidence summary. A fatal SMILES parsing failure, no-op reaction, atom/element-balance failure, or MOPAC SCF failure is removed or placed on hold; ordinary uncertainty is reported as a warning. Explicitly verify that every element in each product is present in the reactants or recorded reaction inputs; never accept an unexplained atom appearing only in the product.
- Use route-level geometric mean for sequential predicted yields. Present the proposed weighted score as a project-defined ranking rule, never as an official score from any upstream model.
- If SynthEx was not run, include one sentence explaining the actual reason, such as missing Gemini API credentials or unavailable runtime assets.
- If ASKCOS cannot run, retain a machine-readable pending artifact and report the reason; do not guess a condition.
- Accept EPI Suite values only from an explicitly identified export or user-transcribed result that includes the input SMILES and units.
- Discovery Studio images are user-supplied. Insert existing images from `visualization/`; this skill does not generate or repair image text.
- Do not make image generation a prerequisite. Missing images and pending MOPAC/EPI inputs must be labeled as pending in the report.

## Required sections

Use the user's requested order: workflow and scoring, target selection, route proposal, reaction standardization, condition prediction and consolidation, EPI Suite assessment, rxn_yields, DRFP, MOPAC, hard gates, and final analysis. Do not include project-defined soft-score or Pareto route ranking when the project has removed that analysis.

## Reproducibility

Record the experiment path, filenames used, model names, available run status, standardized reaction SMILES, and any missing or failed tools. Link or cite local artifacts in the document where practical. Do not silently replace a failed model with a literature route.

## Reference

Read [references/experiment-schema.md](references/experiment-schema.md) before drafting. Use [scripts/build_report.py](scripts/build_report.py) when it is present and appropriate; patch it for the actual experiment path rather than recreating the report workflow from scratch.

## Layout and publishing preferences

- Use a compact two-row or U-shaped workflow figure when a single row is too wide. Give each node a bold, slightly larger Korean main label and a smaller Korean summary phrase below it.
- Optimize table column widths to minimize unused margins and excessive line wrapping. Bold the first category/index column and other important values or conclusions in tables and prose.
- Keep titles and section headings bold and readable, with moderate size differences. Prefer a single-line title when the page width permits.
- Publish exactly one final report for the requested target, e.g. `report/valsartan_synthesis_report.docx`; do not remove unrelated user reports.

## Expanded analysis and figure requirements

- Treat the final DOCX as a reusable example report rather than a compound-specific title page; do not put a target compound name in the report title.
- Store all report figures under `report/figure/` and load them from there in the DOCX. Number captions sequentially as `Figure 1. ...`, `Figure 2. ...`, and so on.
- Put the workflow figure immediately below the workflow/scoring section heading. Use a compact one-row layout for six nodes or a clean two-row/U-shaped layout with connectors aligned to node edge centers; do not allow clipping or large empty box padding. When 3D analysis is part of the experiment, include a `3D 입체구조`/accessibility-visualization node after MOPAC; never include soft-score, Pareto, or final-recommendation nodes.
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
- For molecular structures, never redraw SMILES in the report-writing step. Insert the existing `report/figure/figure_2_detailed_reactions.png` as an actual embedded PNG at the reaction-route location. If the file is missing or cannot be embedded, stop and report the missing asset rather than substituting text-only SMILES or generating a new figure.
- Before embedding any stored figure, open and visually inspect the PNG itself. For `figure_2_detailed_reactions.png`, verify that it has a non-white pixel bounding box and visible structure strokes in both reaction cards; file size, dimensions, or successful DOCX embedding alone are not sufficient validation. After insertion, reopen the DOCX media image and confirm the embedded image still has the same non-white content.
- Use the repository-relative path `report/figure/figure_2_detailed_reactions.png` (not a copied desktop path), embed it with the document library's image insertion API, and never pass the SMILES string as a substitute for the image. Do not call RDKit, MolToImage, Matplotlib, or any fallback drawing routine while writing the report.
- The condition section must contain two actual tables: one titled `1단계 조건 후보 비교` and one titled `2단계 조건 후보 비교`. Each table must have the columns `순위`, `ASKCOS 결과`, and `Parrot 결과`, and the 2단계 table must not be replaced by a paragraph-only interpretation.
- Explain PM7 as a semiempirical quantum-chemical method that uses parameterized approximations to reduce the cost of solving the electronic Schrödinger problem. Explain SCF convergence as repeated updating of electron density and molecular orbitals until the calculated electronic state is self-consistent, and explain that normal termination and a stationary heat of formation support computational convergence rather than experimental success.
- Interpret MOPAC in a chain: convergence status establishes that the calculated structure is numerically usable; heat of formation and gradient support whether the optimized geometry is a stationary, internally consistent structure; HOMO/LUMO and the gap describe the electronic energy-level context; dipole moment describes charge separation and polarity. State explicitly that these properties do not encode solvent, mixing, mass transfer, selectivity, workup, or empirical yield, so they cannot be converted directly into a reaction yield.

## Canonical example contract

- Treat the repository's existing `report/propranolol_synthesis_report.docx` as the canonical visual and structural example. Inspect it before writing a new report and reproduce its compact table style, dark-blue accent, figure placement, heading hierarchy, and prose density.
- The final report must be a clean rebuild from the current skill, not an old report with a correction section appended. Never add headings such as `보강`, `추가 해석`, `출력 상세 보강`, or `최종 결론 보완` after the conclusion. Replace the content under the relevant numbered section instead.
- Use this exact final section order unless an artifact is genuinely missing: (1) workflow and scoring, (2) target selection, (3) AiZynthFinder route, (4) SynthEx status, (5) reaction standardization, (6) ASKCOS·Parrot conditions, (7) EPI Suite, (8) rxn_yields, (9) DRFP, (10) MOPAC, (11) hard gate, (12) research significance and final conclusion, (13) tool/reproducibility summary. If only one route is available, omit arbitrary soft-score/Pareto ranking rather than inventing a comparison section.
- Subsection labels such as `1단계 조건 후보 비교` and `1단계 top-5 reference 결과` must be ordinary indented body paragraphs with bold dark-blue text at body size. Do not use Heading 2, list styles, automatic numbering, or bullet styles for these labels.
- Every table must use explicit column widths in document units. Do not use equal-width columns by default. Make the first index/category column only as wide as its longest label, give explanatory/result columns the remaining width, set compact cell margins, and minimize wrapping. After generation, inspect every table's widths and confirm that no short index column consumes half the page.
- The ASKCOS·Parrot section must contain exactly two step-specific side-by-side tables followed immediately by each step's interpretation. The DRFP section must contain the individual top-5 table(s) and the mean in the same section. The MOPAC section must contain the definition column and Korean terminology explanations in the same section. When additional PM7 results exist, it must also contain separate step 1 and step 2 tables listing every calculated reactant, intermediate, and product with heat of formation, HOMO/LUMO, gap, dipole, gradient, and convergence status, followed by chemical interpretation based on those values; do not replace these tables with a product-only table.
- The final section must contain research significance, one integrated final-analysis summary table, and the reproducibility table. Do not repeat the same conclusion as a free-standing appended section.

## Completion checks before handoff

- Reopen the generated DOCX and list its headings. Confirm there are no headings after the reproducibility summary and no duplicate correction/appendix sections.
- Count the tables and inspect their column widths. Reject the output if tables use equal widths despite unequal content or if a short category/index column is oversized.
- Confirm the document contains the stored `report/figure/` images, contains no inferred inventory information, and remains within ten pages when rendered.

## Revision rules for the compact course example

- Rebuild the example by modifying this skill and its report-building script; do not hand-edit the example DOCX as the primary fix. After each skill revision, regenerate and replace the single canonical DOCX without keeping a backup.
- Do not add a fixed page-count constraint. Keep the workflow prose concise because Figure 1 communicates the sequence, but retain method-specific interpretation paragraphs after tables.
- Under target selection, explain that propranolol is a familiar antihypertensive and that its simple reactant structures and reaction equations make visual comparison and analysis accessible.
- Place `figure_2_detailed_reactions.png` inside the reaction-standardization subsection, immediately after the standardization explanation. Do not place it under target selection or the raw AiZynthFinder route subsection and do not regenerate it.
- The conclusion must be a prose research-significance paragraph followed by a final-analysis summary table; do not repeat the conclusion as a separate long prose block.
- Remove file names, local paths, artifact paths, report dates, and experiment-folder paths from the published DOCX. Repository identity and repository URL may remain. Do not infer inventory, supplier, or ZINC information.
- Use the word `fingerprint`, not `분자지문`. For DRFP, print all five reference reaction SMILES in full (wrapping is allowed, truncation with an ellipsis is forbidden), along with reference-set size, individual similarity, and reference yield.
- Keep SynthEx status to one concise three-sentence paragraph. Do not repeat the same missing-runtime explanation elsewhere.
- The MOPAC table contains calculated values only. Explain PM7, SCF convergence, normal termination, and stationary heat of formation in prose; do not make a terminology-definition table. Omit wall-clock and CPU time.
- The reproducibility table has only tool/model, purpose, input, output, and execution status columns. Put performance and limitations in the relevant method subsections, not in that table.
- If `experiment/references.txt` exists, read it and place its bibliography on the final page. References may include official documentation and peer-reviewed sources. Do not claim that PM7 alone proves synthetic feasibility: reaction-level interpretation requires reactant, intermediate, product, and preferably transition-state or reaction-path calculations.
- The final-analysis summary table must contain exactly one concise row for each review item: `합성 경로`, `합성 조건`, `수율`, `DRFP`, `MOPAC`, and `EPI Suite`. Do not omit evidence; compress it into the row rather than adding a repeated conclusion paragraph.
- The reaction-standardization section must include one detailed table with step, reactants, product, and the exact standardized reaction SMILES. If an element appears only in a product, state the atom-balance hard gate and hold downstream steps that depend on the invalid intermediate.
- When a route is regenerated after an atom-balance failure, explain the provenance chain in the route-selection rationale: the original detailed route figure must be shown with the unexplained product-only atom error; the failed search due to missing supplier-stock coverage must be stated; the minimally added supplier-stock molecule and its documented source must be named; and the regenerated route must be shown in a separate new detailed-route figure. Do not present the regenerated route as if it were the original search output.
- For the regenerated supplier-stock route, use the exact two forward reactions `ClCC1CO1.Oc1cccc2ccccc12>>C1OC1COc1cccc2ccccc12` and `CC(C)N.C1OC1COc1cccc2ccccc12>>CC(C)NCC(O)COc1cccc2ccccc12` as canonical downstream inputs. Recompute dependent rxn_yields, DRFP, MOPAC, and visualization artifacts; never reuse results from the invalid chlorohydrin route.
- The workflow figure and report must not contain `soft score`, `Pareto`, or `최종 추천` route-ranking language.
- In the final reproducibility/status table, the execution-status cell must contain only one of `실행 성공` or `미실행`; put all performance, interpretation, and limitations in the method prose.
- Functional comparison and interpretation must be written as connected prose immediately below the relevant condition tables, never embedded as a replacement for the tables.
- Do not repeat the standardized reaction route in both prose and table when it is already represented by Figure 2; use the standardization table as the single detailed record and keep surrounding prose minimal.
- Reuse the existing PNG files under `report/figure/` exactly as stored. The skill may validate and embed them but must not redraw, regenerate, crop, or synthesize replacement molecular-structure images.
- DRFP tables must contain bare numeric similarity and yield values. Split each full reference reaction SMILES at `>>` with a line break inside the cell rather than writing labels such as `Tanimoto =` or truncating the reaction.
- MOPAC values must be parsed from the available `.out`/`.arc` artifacts or equivalent stored results. Never replace available HOMO, LUMO, gap, dipole, or gradient values with `데이터 없음`. Do not add rows that merely say a termination or stationary status is unknown when the artifact already records it; use concise status wording such as `achieved`.
- If the hard-gate checks find no failure, report that fact in one sentence rather than reproducing a multi-item checklist.
- The research-significance subsection should contain only two or three sentences about integrated, multidimensional review; do not repeat the route, all numerical results, and handling cautions there.
- For expanded PM7/MOPAC analysis, explain the chemical implication of each observation: an electron-rich nucleophile generally has greater donating character toward an electrophilic center, an electron-poor electrophilic carbon is more susceptible to nucleophilic attack, and steric shielding or a poorly aligned approach can suppress that pathway. State that these are mechanistic tendencies, not yield predictions, and support them with charge, orbital, geometry, and reaction-path evidence.
- When MOPAC is available, reuse the stored `.mop` input style for reactants, intermediates, and products rather than assuming only the final product can be calculated. Report convergence separately for every structure and never infer missing values.
- For Discovery Studio visualization, generate only portable 3D input files when requested; do not synthesize replacement report figures. Use space-filling/CPK display, element colors, and explicit reaction-center atom marking. Treat fixed reactant poses as qualitative accessibility illustrations, not transition states or proof of feasibility.
- Use 11 pt as the fixed body-text size in the report; ordinary subsection labels and their bold accent text are also 11 pt. Keep only the main title and numbered section headings larger.
- Review `experiment/references.txt` as a real bibliography input. Include the EPA EPI Suite official page, primary or official documentation for AiZynthFinder, ASKCOS, Parrot, rxn_yields, DRFP, and MOPAC, and a peer-reviewed or scholarly precedent for PM7/MOPAC reaction-path or synthetic-feasibility analysis when available.
