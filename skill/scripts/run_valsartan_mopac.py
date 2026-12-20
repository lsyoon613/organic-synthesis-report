from pathlib import Path
from rdkit import Chem
from rdkit.Chem import AllChem
import subprocess

root = Path(__file__).parents[2]; out = root / "experiment" / "valsartan" / "mopac_solved_route"
out.mkdir(parents=True, exist_ok=True)
molecules = {
    "step1_reactant_1_keto_acid": "CC(C)C(=O)C(=O)O",
    "step1_reactant_2_bromobenzylamine": "NCc1ccc(Br)cc1",
    "step2_reactant_1_pentanoyl_chloride": "CCCCC(=O)Cl",
    "step2_reactant_2_bromobenzyl_valine": "CC(C)C(NCc1ccc(Br)cc1)C(=O)O",
    "step3_reactant_1_boronate_tetrazole": "OB(O)c1ccccc1-c1nn[nH]n1",
    "step3_reactant_2_pentanoyl_bromointermediate": "CCCCC(=O)N(Cc1ccc(Br)cc1)C(C(=O)O)C(C)C",
}
mopac = Path(r"C:\Users\DS\mopac-23.2.6\mopac-23.2.6-win\bin\mopac.exe")
for name, smiles in molecules.items():
    mol = Chem.AddHs(Chem.MolFromSmiles(smiles)); AllChem.EmbedMolecule(mol, randomSeed=20261220); AllChem.MMFFOptimizeMolecule(mol, maxIters=500)
    conf = mol.GetConformer(); lines = [f"PM7 OPT EPS=0.1 GNORM=0.1", name, ""]
    for atom in mol.GetAtoms():
        q = conf.GetAtomPosition(atom.GetIdx()); lines.append(f"{atom.GetSymbol():2s} {q.x: .8f} 1 {q.y: .8f} 1 {q.z: .8f} 1")
    inp = out / f"{name}.mop"; inp.write_text("\n".join(lines) + "\n", encoding="ascii")
    subprocess.run([str(mopac), str(inp)], cwd=out, check=False, capture_output=True, text=True)
print(out)
