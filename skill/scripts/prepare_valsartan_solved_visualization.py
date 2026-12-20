from pathlib import Path
from rdkit import Chem
from rdkit.Chem import AllChem

out=Path(__file__).parents[2]/'experiment'/'valsartan'/'visualization_solved'; out.mkdir(parents=True,exist_ok=True)
mols={'step1_reactant_1_keto_acid':'CC(C)C(=O)C(=O)O','step1_reactant_2_bromobenzylamine':'NCc1ccc(Br)cc1','step2_reactant_1_pentanoyl_chloride':'CCCCC(=O)Cl','step2_reactant_2_bromobenzyl_valine':'CC(C)C(NCc1ccc(Br)cc1)C(=O)O','step3_reactant_1_boronate_tetrazole':'OB(O)c1ccccc1-c1nn[nH]n1','step3_reactant_2_pentanoyl_bromointermediate':'CCCCC(=O)N(Cc1ccc(Br)cc1)C(C(=O)O)C(C)C'}
for name,s in mols.items():
 m=Chem.AddHs(Chem.MolFromSmiles(s)); AllChem.EmbedMolecule(m,randomSeed=20261220); AllChem.MMFFOptimizeMolecule(m,maxIters=500); m=Chem.RemoveHs(m); Chem.MolToMolFile(m,str(out/(name+'.sdf'))); Chem.MolToPDBFile(m,str(out/(name+'.pdb')))
(out/'README.txt').write_text('Discovery Studio files for the corrected AiZynthFinder solved route.\nStep 1: keto acid + 4-bromobenzylamine. Step 2: pentanoyl chloride + bromobenzyl valine intermediate. Step 3: tetrazole boronic acid + pentanoyl bromointermediate.\n',encoding='utf8')
print(out)
