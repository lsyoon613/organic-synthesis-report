import json
from pathlib import Path
import numpy as np
from rxnfp.models import SmilesClassificationModel

root = Path(__file__).parents[2]; e = root / "experiment" / "valsartan"
rxns = [x.strip() for x in (e / "valsartan_standardized_reactions.txt").read_text().splitlines() if x.strip()]
modeldir = Path(r"C:\Users\DS\chem_models\rxn_yields\trained_models\uspto\uspto_milligram_random_test_epochs_2_pretrained")
checkpoint = next(modeldir.glob("checkpoint-*"))
model = SmilesClassificationModel("bert", str(checkpoint), num_labels=1, args={"regression": True, "silent": True, "use_multiprocessing": False, "use_multiprocessing_for_evaluation": False}, use_cuda=False)
raw, _ = model.predict(rxns)
pred = np.clip(np.asarray(raw, dtype=float) * 26.6421599114049 + 56.841558623497804, 0, 100) / 100
out = [{"step": i + 1, "reaction_smiles": r, "predicted_yield": float(v), "model": "rxn_yields USPTO milligram random test epochs 2 pretrained"} for i, (r, v) in enumerate(zip(rxns, pred))]
(e / "valsartan_rxn_yields_standardized.json").write_text(json.dumps(out, ensure_ascii=False, indent=2))
print(json.dumps(out, ensure_ascii=False))
