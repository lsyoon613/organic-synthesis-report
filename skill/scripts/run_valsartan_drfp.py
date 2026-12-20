import json
from pathlib import Path
import numpy as np
import pandas as pd
from drfp import DrfpEncoder

root = Path(__file__).parents[2]
e = root / "experiment" / "valsartan"
rxns = [x.strip() for x in (e / "valsartan_standardized_reactions.txt").read_text().splitlines() if x.strip()]
ref = pd.concat([pd.read_csv(root.parent / "chem_models" / "drfp" / "data" / "uspto_yields_above.csv"), pd.read_csv(root.parent / "chem_models" / "drfp" / "data" / "uspto_yields_below.csv")], ignore_index=True).dropna(subset=["rxn", "yield"]).drop_duplicates("rxn").sample(n=5000, random_state=20261220)
fps = DrfpEncoder.encode(rxns + ref.rxn.tolist(), n_folded_length=2048)
target = np.asarray(fps[:len(rxns)], dtype=np.uint8)
reference = np.asarray(fps[len(rxns):], dtype=np.uint8)
def sim(a, b):
    inter = np.logical_and(a, b).sum(axis=1); union = np.logical_or(a, b).sum(axis=1)
    return np.divide(inter, union, out=np.zeros_like(inter, dtype=float), where=union != 0)
(e / "valsartan_drfp_standardized.json").write_text(json.dumps({"reactions": rxns, "n_bits": 2048, "active_bits": [int(x.sum()) for x in target], "fingerprints": target.tolist()}, ensure_ascii=False, indent=2))
out = []
for i, fp in enumerate(target):
    scores = sim(fp, reference); order = np.argsort(-scores)[:10]
    top = [{"similarity": float(scores[j]), "yield": float(ref.iloc[j]["yield"]), "split": str(ref.iloc[j]["split"]), "reaction": str(ref.iloc[j]["rxn"])} for j in order]
    out.append({"step": i + 1, "target_reaction": rxns[i], "reference_size": len(ref), "top10": top, "top1_similarity": top[0]["similarity"], "top5_mean_similarity": float(np.mean([z["similarity"] for z in top[:5]]))})
(e / "valsartan_drfp_similarity.json").write_text(json.dumps(out, ensure_ascii=False, indent=2))
print(json.dumps([{k: x[k] for k in ("step", "top1_similarity", "top5_mean_similarity")} for x in out]))
