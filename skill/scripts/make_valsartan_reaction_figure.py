from pathlib import Path
from io import BytesIO
from PIL import Image
import numpy as npx
from rdkit import Chem
from rdkit.Chem import Draw
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import Rectangle, FancyArrowPatch

ROOT=Path(__file__).parents[2]; OUT=ROOT/'report'/'figure'; OUT.mkdir(parents=True,exist_ok=True)
blue='#1F4E79'
if Path('C:/Windows/Fonts/malgun.ttf').exists():
 font_manager.fontManager.addfont('C:/Windows/Fonts/malgun.ttf'); plt.rcParams['font.family']='Malgun Gothic'
rxns=[
 ('1단계','CC(C)C(=O)C(=O)O','α-ketoisovaleric acid','NCc1ccc(Br)cc1','4-브로모벤질아민','CC(C)C(NCc1ccc(Br)cc1)C(=O)O','브로모벤질 발린 유도체'),
 ('2단계','CCCCC(=O)Cl','펜타노일 클로라이드','CC(C)C(NCc1ccc(Br)cc1)C(=O)O','브로모벤질 발린 유도체','CCCCC(=O)N(Cc1ccc(Br)cc1)C(C(=O)O)C(C)C','N-펜타노일 브로모 중간체'),
 ('3단계','OB(O)c1ccccc1-c1nn[nH]n1','테트라졸-페닐보론산','CCCCC(=O)N(Cc1ccc(Br)cc1)C(C(=O)O)C(C)C','N-펜타노일 브로모 중간체','CCCCC(=O)N(Cc1ccc(-c2ccccc2-c2nn[nH]n2)cc1)C(C(=O)O)C(C)C','발사르탄'),
]
def molimg(s):
 m=Chem.MolFromSmiles(s); return npx.asarray(Draw.MolToImage(m,size=(500,300),kekulize=True))
fig,axs=plt.subplots(3,1,figsize=(16,12),dpi=180); fig.patch.set_facecolor('white')
for ax,(step,s1,n1,s2,n2,prod,np) in zip(axs,rxns):
 ax.set_xlim(0,16); ax.set_ylim(0,5); ax.axis('off'); ax.add_patch(Rectangle((.15,.20),15.7,4.55,fc='white',ec='#D7E5F2',lw=1.4,zorder=0))
 ax.text(.42,4.36,step,fontsize=16,color=blue,weight='bold',va='center'); ax.text(1.55,4.36,'AiZynthFinder 반응 후보',fontsize=11,color='#4B6380',va='center')
 parts=[(s1,n1,1.9),(s2,n2,5.5)] if s2 else [(s1,n1,3.4)]
 for sm,n,x in parts:
  ax.imshow(molimg(sm),extent=(x-1.45,x+1.45,1.75,3.75),aspect='auto',zorder=2); ax.text(x,1.48,n,ha='center',fontsize=9.5,color=blue,weight='bold'); ax.text(x,1.12,sm,ha='center',va='top',fontsize=6.5,family='monospace',color='#4B6380')
 if s2: ax.text(3.7,2.7,'+',fontsize=25,ha='center',color=blue)
 ax.add_patch(FancyArrowPatch((6.9,2.7),(10.3,2.7),arrowstyle='-|>',mutation_scale=18,lw=2.2,color=blue))
 if ' + ' in prod:
  p1,p2=prod.split(' + '); ax.text(11.3,3.1,p1,ha='center',fontsize=10,color=blue,weight='bold'); ax.text(11.3,2.65,p2,ha='center',fontsize=10,color=blue,weight='bold'); ax.text(11.3,1.8,np,ha='center',fontsize=9,color=blue,weight='bold'); ax.text(11.3,1.1,prod,ha='center',va='top',fontsize=6.5,family='monospace',color='#4B6380')
 else:
  ax.imshow(molimg(prod),extent=(11.1,14.5,1.75,3.75),aspect='auto',zorder=2); ax.text(12.8,1.48,np,ha='center',fontsize=9.5,color=blue,weight='bold'); ax.text(12.8,1.12,prod,ha='center',va='top',fontsize=6.5,family='monospace',color='#4B6380')
fig.text(.5,.012,'Figure 2. 발사르탄 후보 경로의 단계별 반응 정보 시각화',ha='center',fontsize=14,weight='bold',color=blue)
plt.subplots_adjust(top=.98,bottom=.055,hspace=.18); fig.savefig(OUT/'figure_2_valsartan_detailed_reactions.png',dpi=180,bbox_inches='tight'); plt.close(fig)
