import json
from pathlib import Path
import numpy as np
from rxnfp.models import SmilesClassificationModel

ROOT = Path(__file__).parents[2]
E = ROOT / "experiment"
MODEL = Path(r"C:\Users\DS\chem_models\rxn_yields\trained_models\uspto\uspto_milligram_random_test_epochs_2_pretrained")
checkpoint = next(MODEL.glob("checkpoint-*"))
rxns = [x["reaction_smiles"] for x in json.loads((E / "propranolol_standardized_reactions.json").read_text(encoding="utf-8"))]
model = SmilesClassificationModel("bert", str(checkpoint), num_labels=1, args={"regression": True, "silent": True, "use_multiprocessing": False, "use_multiprocessing_for_evaluation": False}, use_cuda=False)
raw, _ = model.predict(rxns)
mean, std = 56.841558623497804, 26.6421599114049
pred = np.clip(np.asarray(raw, dtype=float) * std + mean, 0, 100)
out = []
for i, rxn in enumerate(rxns):
    out.append({"step": i + 1, "reaction_smiles": rxn, "predicted_yield": float(pred[i] / 100), "model": "rxn_yields USPTO milligram random test epochs 2 pretrained"})
(E / "propranolol_rxn_yields_standardized.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(out, ensure_ascii=False))
