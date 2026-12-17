from pathlib import Path
from rdkit import Chem
from rdkit.Chem import AllChem

ROOT=Path(__file__).parents[2]; OUT=ROOT/'experiment'/'mopac_additional'
OUT.mkdir(parents=True,exist_ok=True)
MOLECULES={
 'step1_isopropylamine':'CC(C)N',
 'step1_ethylene_oxide':'C1CO1',
 'step1_chlorohydrin_intermediate':'CC(C)NCC(O)CCl',
 'step2_chlorohydrin_intermediate':'CC(C)NCC(O)CCl',
 'step2_1_naphthol':'Oc1cccc2ccccc12',
 'step2_propranolol':'CC(C)NCC(O)COc1cccc2ccccc12',
}
for name,smiles in MOLECULES.items():
 m=Chem.AddHs(Chem.MolFromSmiles(smiles)); assert m is not None
 if AllChem.EmbedMolecule(m,randomSeed=20261217,useRandomCoords=False)!=0: raise RuntimeError(name)
 AllChem.MMFFOptimizeMolecule(m,maxIters=500)
 conf=m.GetConformer()
 lines=['PM7 OPT EPS=0.1 GNORM=0.1','Additional stepwise PM7 geometry optimization '+name,'']
 for atom in m.GetAtoms():
  q=conf.GetAtomPosition(atom.GetIdx()); lines.append(f'{atom.GetSymbol():2s} {q.x: .8f} 1 {q.y: .8f} 1 {q.z: .8f} 1')
 (OUT/(name+'.mop')).write_text('\n'.join(lines)+'\n',encoding='ascii')
print(OUT)
