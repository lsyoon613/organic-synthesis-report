from pathlib import Path
from rdkit import Chem
from rdkit.Chem import AllChem
from rdkit.Geometry import Point3D

ROOT=Path(__file__).parents[2]; OUT=ROOT/'experiment'/'visualization'
OUT.mkdir(parents=True,exist_ok=True)
MOLECULES={'isopropylamine':'CC(C)N','ethylene_oxide':'C1CO1','chlorohydrin_intermediate':'CC(C)NCC(O)CCl','1_naphthol':'Oc1cccc2ccccc12'}
def make(smiles):
 m=Chem.AddHs(Chem.MolFromSmiles(smiles)); assert m is not None
 AllChem.EmbedMolecule(m,randomSeed=20261217,useRandomCoords=False); AllChem.MMFFOptimizeMolecule(m,maxIters=500); m=Chem.RemoveHs(m); return m
def mark(m,indices):
 for a in m.GetAtoms():
  hit=a.GetIdx() in indices; a.SetProp('ReactionCenter','YES' if hit else 'NO'); a.SetProp('DisplayColor','orange' if hit else 'element'); a.SetAtomMapNum(1 if hit else 0)
def write(name,m):
 w=Chem.SDWriter(str(OUT/f'{name}.sdf')); w.write(m); w.close(); Chem.MolToPDBFile(m,str(OUT/f'{name}.pdb'))
def one_pose(name,m,translation,center):
 c=m.GetConformer(); conf=Chem.Conformer(m.GetNumAtoms())
 for i in range(m.GetNumAtoms()):
  q=c.GetAtomPosition(i); conf.SetAtomPosition(i,Point3D(q.x+translation[0],q.y+translation[1],q.z+translation[2]))
 m.RemoveAllConformers(); m.AddConformer(conf); mark(m,[center]); write(name,m)
def combined(name,items,translations,centers):
 combo=Chem.CombineMols(items[0],items[1]); conf=Chem.Conformer(combo.GetNumAtoms()); offsets=[0,items[0].GetNumAtoms()]
 for j,m in enumerate(items):
  c=m.GetConformer(); t=translations[j]
  for i in range(m.GetNumAtoms()):
   q=c.GetAtomPosition(i); conf.SetAtomPosition(offsets[j]+i,Point3D(q.x+t[0],q.y+t[1],q.z+t[2]))
 combo.RemoveAllConformers(); combo.AddConformer(conf); mark(combo,[offsets[0]+centers[0],offsets[1]+centers[1]]); write(name,combo)
centers={'isopropylamine':3,'ethylene_oxide':0,'chlorohydrin_intermediate':7,'1_naphthol':0}
for n,s in MOLECULES.items():
 m=make(s); mark(m,[centers[n]]); write(n,m)
combined('step1_reactants_space_filling',[make(MOLECULES['isopropylamine']),make(MOLECULES['ethylene_oxide'])],[(0,0,0),(3.0,0,0)],[3,0])
step1a=make(MOLECULES['isopropylamine']); step1b=make(MOLECULES['ethylene_oxide']); one_pose('step1_isopropylamine_pose',step1a,(0,0,0),3); one_pose('step1_ethylene_oxide_pose',step1b,(3.0,0,0),0)
combined('step2_reactants_space_filling',[make(MOLECULES['chlorohydrin_intermediate']),make(MOLECULES['1_naphthol'])],[(0,0,0),(-2.2,0,0)],[7,0])
step2a=make(MOLECULES['chlorohydrin_intermediate']); step2b=make(MOLECULES['1_naphthol']); one_pose('step2_chlorohydrin_intermediate_pose',step2a,(0,0,0),7); one_pose('step2_1_naphthol_pose',step2b,(-2.2,0,0),0)
(OUT/'README.txt').write_text('Discovery Studio input set\n\nOpen the *_pose.sdf files one by one for the fixed, shared reaction orientation, or open *_space_filling.sdf for both reactants together. Use Space Filling/CPK display, element coloring, and select atoms with atom-map number 1 for orange or red. Step 1 center: isopropylamine N and ethylene oxide ring carbon. Step 2 center: chlorohydrin C bearing Cl and 1-naphthol O. These are qualitative starting orientations, not optimized transition states or proof of reaction feasibility.\n',encoding='utf-8')
print(OUT)
