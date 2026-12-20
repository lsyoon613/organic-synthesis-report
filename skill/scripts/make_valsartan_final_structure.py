from pathlib import Path
from rdkit import Chem
from rdkit.Chem import AllChem

smiles='CCCCC(=O)N(Cc1ccc(-c2ccccc2-c2nn[nH]n2)cc1)C(C(=O)O)C(C)C'
targets=[Path(r'C:\Users\DS\figure_prototype'),Path(__file__).parents[2]/'experiment'/'valsartan'/'visualization_solved']
m=Chem.AddHs(Chem.MolFromSmiles(smiles)); AllChem.EmbedMolecule(m,randomSeed=20261220); AllChem.MMFFOptimizeMolecule(m,maxIters=1000); m=Chem.RemoveHs(m)
for out in targets:
 out.mkdir(parents=True,exist_ok=True); Chem.MolToMolFile(m,str(out/'valsartan_final.sdf')); Chem.MolToPDBFile(m,str(out/'valsartan_final.pdb')); (out/'valsartan_final_smiles.txt').write_text(smiles+'\n',encoding='utf8')
print('written')
