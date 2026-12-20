from pathlib import Path
from rdkit import Chem
from rdkit.Chem import Draw

out=Path(r'C:\Users\DS\figure_prototype'); out.mkdir(parents=True,exist_ok=True)
blue=(31,78,121); red=(220,40,40); green=(30,150,60); orange=(240,140,20)
def atom(m,smarts):
 q=m.GetSubstructMatch(Chem.MolFromSmarts(smarts.split(':',1)[-1])); return q[0] if q else None
def save(step,items,roles,caption):
 ms=[]; hs=[]; cols=[]; legends=[]
 for sm,name in items:
  m=Chem.MolFromSmiles(sm); ids=[atom(m,x) for x in roles[name]]; ids=[i for i in ids if i is not None]
  ms.append(m); hs.append(ids); cols.append({i:(red if roles[name][j].startswith('NUCLEO') else green if roles[name][j].startswith('ELECTRO') or roles[name][j].startswith('COUPLING') else orange) for j,i in enumerate(ids)}) ; legends.append(name)
 img=Draw.MolsToGridImage(ms,molsPerRow=len(ms),subImgSize=(520,390),legends=legends,highlightAtomLists=hs,highlightAtomColors=cols,useSVG=False)
 img.save(out/f'{step}_reaction_centers.png'); (out/f'{step}_reaction_centers.txt').write_text(caption,encoding='utf8')
save('step1',[('CC(C)C(=O)C(=O)O','α-ketoisovaleric acid'),('NCc1ccc(Br)cc1','4-bromobenzylamine')],{'α-ketoisovaleric acid':['ELECTROPHILE:CC(=O)C','ELECTROPHILE:CC(=O)C'],'4-bromobenzylamine':['NUCLEOPHILE:[NH2]']},'Step 1: nucleophile = amine N; electrophile = keto carbonyl C; carbonyl O is the reaction center for imine/reductive amination.')
save('step2',[('CCCCC(=O)Cl','pentanoyl chloride'),('CC(C)C(NCc1ccc(Br)cc1)C(=O)O','bromobenzyl valine intermediate')],{'pentanoyl chloride':['ELECTROPHILE:C(=O)','LEAVING GROUP:Cl'],'bromobenzyl valine intermediate':['NUCLEOPHILE:[NH]']},'Step 2: nucleophile = amine N; electrophile = acid-chloride carbonyl C; leaving group = Cl.')
save('step3',[('OB(O)c1ccccc1-c1nn[nH]n1','tetrazole phenyl boronic acid'),('CCCCC(=O)N(Cc1ccc(Br)cc1)C(C(=O)O)C(C)C','bromo intermediate')],{'tetrazole phenyl boronic acid':['COUPLING: c-B'],'bromo intermediate':['COUPLING: c-Br','LEAVING GROUP:Br']},'Step 3 Suzuki coupling: coupling carbon = aryl C bonded to B and aryl C bonded to Br; B and Br are leaving-group sites. This is not a nucleophile/electrophile mechanism in the simple SN2 sense.')
(out/'README.txt').write_text('Reaction-center prototypes for Discovery Studio. Red = nucleophile, green = electrophilic/coupling carbon, orange = leaving-group atom/site. Step 3 is Suzuki coupling, so use coupling atoms rather than assigning a simple nucleophile. Atom highlights are qualitative guides for selecting the interaction/bonding region; they are not transition-state geometries.\n',encoding='utf8')
