from pathlib import Path
from rdkit import Chem
from rdkit.Chem import AllChem
from rdkit.Geometry import Point3D
import subprocess

root=Path(__file__).parents[2]; out=root/'experiment'/'valsartan'/'mopac_extended'; out.mkdir(parents=True,exist_ok=True)
mopac=Path(r'C:\Users\DS\mopac-23.2.6\mopac-23.2.6-win\bin\mopac.exe')
pairs={'step1_keto_acid_amine':('CC(C)C(=O)C(=O)O','NCc1ccc(Br)cc1'),'step2_acyl_chloride_valine':('CCCCC(=O)Cl','CC(C)C(NCc1ccc(Br)cc1)C(=O)O'),'step3_boronate_bromointermediate':('OB(O)c1ccccc1-c1nn[nH]n1','CCCCC(=O)N(Cc1ccc(Br)cc1)C(C(=O)O)C(C)C')}
def make(smi,shift):
 m=Chem.AddHs(Chem.MolFromSmiles(smi)); AllChem.EmbedMolecule(m,randomSeed=20261221); AllChem.MMFFOptimizeMolecule(m,maxIters=500); c=m.GetConformer(); q=Chem.Conformer(m.GetNumAtoms())
 for i in range(m.GetNumAtoms()):
  p=c.GetAtomPosition(i); q.SetAtomPosition(i,Point3D(p.x+shift[0],p.y+shift[1],p.z+shift[2]))
 m.RemoveAllConformers(); m.AddConformer(q); return m
def combined(a,b):
 m1=make(a,(0,0,0)); m2=make(b,(7,0,0)); combo=Chem.CombineMols(m1,m2); c=Chem.Conformer(combo.GetNumAtoms())
 for i,m in enumerate((m1,m2)):
  conf=m.GetConformer(); off=0 if i==0 else m1.GetNumAtoms()
  for j in range(m.GetNumAtoms()): c.SetAtomPosition(off+j,conf.GetAtomPosition(j))
 combo.RemoveAllConformers(); combo.AddConformer(c); return combo
def run(name,mol,cosmo):
 conf=mol.GetConformer(); lines=[f'PM7 OPT GNORM=0.1'+(' EPS=78.4' if cosmo else ''),name+(' aqueous COSMO' if cosmo else ' gas phase'),'']
 for a in mol.GetAtoms():
  p=conf.GetAtomPosition(a.GetIdx()); lines.append(f'{a.GetSymbol():2s} {p.x: .8f} 1 {p.y: .8f} 1 {p.z: .8f} 1')
 f=out/f'{name}{"_cosmo" if cosmo else "_gas"}.mop'; f.write_text('\n'.join(lines)+'\n',encoding='ascii'); subprocess.run([str(mopac),str(f)],cwd=out,check=False,capture_output=True)
for name,(a,b) in pairs.items():
 run(name,combined(a,b),False); run(name,combined(a,b),True)
print(out)
