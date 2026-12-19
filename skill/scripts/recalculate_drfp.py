import json
from pathlib import Path
import numpy as np
import pandas as pd
from drfp import DrfpEncoder

ROOT = Path(__file__).parents[2]
E = ROOT / "experiment"
rxns = [x["reaction_smiles"] for x in json.loads((E / "propranolol_standardized_reactions.json").read_text(encoding="utf-8"))]
ref = pd.concat([pd.read_csv(ROOT.parent / "chem_models" / "drfp" / "data" / "uspto_yields_above.csv"), pd.read_csv(ROOT.parent / "chem_models" / "drfp" / "data" / "uspto_yields_below.csv")], ignore_index=True)
ref = ref.dropna(subset=["rxn", "yield"]).drop_duplicates("rxn").sample(n=5000, random_state=20261220)
all_rxns = rxns + ref["rxn"].tolist()
fps = DrfpEncoder.encode(all_rxns, n_folded_length=2048)
target = np.asarray(fps[:len(rxns)], dtype=np.uint8)
reference = np.asarray(fps[len(rxns):], dtype=np.uint8)

def sim(a, b):
    inter = np.logical_and(a, b).sum(axis=1)
    union = np.logical_or(a, b).sum(axis=1)
    return np.divide(inter, union, out=np.zeros_like(inter, dtype=float), where=union != 0)

summary = {"reactions": rxns, "n_bits": 2048, "active_bits": [int(x.sum()) for x in target], "fingerprints": target.tolist()}
(E / "propranolol_drfp_standardized.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
out = []
for i, fp in enumerate(target):
    scores = sim(fp, reference)
    order = np.argsort(-scores)[:10]
    top = [{"similarity": float(scores[j]), "yield": float(ref.iloc[j]["yield"]), "split": str(ref.iloc[j]["split"]), "reaction": str(ref.iloc[j]["rxn"])} for j in order]
    out.append({"target_reaction": rxns[i], "reference_size": len(ref), "top10": top, "top1_similarity": top[0]["similarity"], "top5_mean_similarity": float(np.mean([x["similarity"] for x in top[:5]]))})
(E / "propranolol_drfp_similarity.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
print(E / "propranolol_drfp_similarity.json")
