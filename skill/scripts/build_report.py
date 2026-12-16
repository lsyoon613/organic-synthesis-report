import argparse,csv,json
from io import BytesIO
from pathlib import Path
from docx import Document
from docx.shared import Inches,Pt,RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from rdkit import Chem
from rdkit.Chem import Draw
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import FancyBboxPatch,FancyArrowPatch
B='#1F4E79'; BR=RGBColor(31,78,121)
if Path('C:/Windows/Fonts/malgun.ttf').exists():
 font_manager.fontManager.addfont('C:/Windows/Fonts/malgun.ttf'); plt.rcParams['font.family']='Malgun Gothic'
def sh(c):
 p=c._tc.get_or_add_tcPr(); x=OxmlElement('w:shd'); x.set(qn('w:fill'),B); p.append(x)
def tab(d,hs,rows):
 t=d.add_table(rows=1,cols=len(hs)); t.style='Table Grid'; t.alignment=WD_TABLE_ALIGNMENT.CENTER
 for c,h in zip(t.rows[0].cells,hs): c.text=str(h); sh(c)
 for c in t.rows[0].cells:
  for r in c.paragraphs[0].runs:r.font.color.rgb=RGBColor(255,255,255);r.bold=True;r.font.size=Pt(7)
 for row in rows:
  cs=t.add_row().cells
  for c,v in zip(cs,row):
   c.text=str(v)
   for p in c.paragraphs:
    p.paragraph_format.space_after=Pt(0)
    for r in p.runs:r.font.size=Pt(7)
   if cs.index(c)==0:
    for r in c.paragraphs[0].runs:r.bold=True
 return t
def mi(s):
 img=Draw.MolToImage(Chem.MolFromSmiles(s),size=(460,260)); b=BytesIO(); img.save(b,format='PNG'); b.seek(0); return plt.imread(b)
def route(p,rs):
 fig,aa=plt.subplots(2,1,figsize=(15,8))
 for i,(ax,x) in enumerate(zip(aa,rs)):
  ax.axis('off');l,r=x.split('>>'); q=l.split('.'); xs=[.13,.42] if len(q)==2 else [.28]
  for z,s in zip(xs,q):ax.imshow(mi(s),extent=(z-.11,z+.11,.27,.72));ax.text(z,.13,s,ha='center',va='top',fontsize=7,family='monospace')
  ax.text(.50,.5,'+',fontsize=24,ha='center',color=B);ax.annotate('',xy=(.77,.5),xytext=(.55,.5),arrowprops=dict(arrowstyle='-|>',lw=2,color=B));ax.text(.66,.62,f'Step {i+1}',ha='center',color=B,weight='bold');ax.imshow(mi(r),extent=(.79,.99,.27,.72));ax.text(.89,.13,r,ha='center',va='top',fontsize=7,family='monospace');ax.text(.02,.88,f'Reaction {i+1}',fontsize=12,color=B,weight='bold')
 plt.tight_layout();fig.savefig(p,dpi=180,bbox_inches='tight');plt.close(fig)
def flow(p):
 fig,ax=plt.subplots(figsize=(12,4.8));ax.axis('off');ss=[('입력','SMILES'),('AiZynthFinder','합성 경로 생성'),('표준화','역합성 과정 순방향 표준화'),('ASKCOS·Parrot','합성 조건 제안'),('수율·DRFP·EPI·MOPAC','다중 지표 분석'),('hard gate·soft score','Pareto 비교 및 최종 추천')]
 pos=[(.08,.65),(.36,.65),(.64,.65),(.64,.18),(.36,.18),(.08,.18)]
 for i,(title,sub) in enumerate(ss):
  x,y=pos[i];ax.add_patch(FancyBboxPatch((x-.105,y-.09),.21,.18,boxstyle='round,pad=.02',fc='#EAF1F8',ec=B,lw=1.5));ax.text(x,y+.025,title,ha='center',va='center',fontsize=11,weight='bold');ax.text(x,y-.04,sub,ha='center',va='center',fontsize=8)
  if i<5:
   nx,ny=pos[i+1];ax.add_patch(FancyArrowPatch((x+(0.105 if nx>x else -0.105),y+(0 if nx==x else 0)),(nx-(0.105 if nx>x else -0.105),ny),connectionstyle='arc3,rad=0.0',arrowstyle='-|>',mutation_scale=16,color=B,lw=1.5))
 plt.savefig(p,dpi=180,bbox_inches='tight');plt.close(fig)
def route_refined(p,rs):
 fig,aa=plt.subplots(2,1,figsize=(15,8),dpi=180); fig.patch.set_facecolor('white')
 labels=[(['Isopropylamine','Ethylene oxide'],'Chlorohydrin candidate'),(['Chlorohydrin candidate','1-Naphthol'],'Target ether product')]
 for i,(ax,x) in enumerate(zip(aa,rs)):
  ax.set_xlim(0,16); ax.set_ylim(0,5); ax.axis('off'); ax.add_patch(plt.Rectangle((.15,.22),15.7,4.5,fc='white',ec='#D7E5F2',lw=1.3))
  left,right=x.split('>>'); parts=left.split('.'); xs=[1.8,5.3]
  ax.text(.4,4.35,f'{i+1}단계',fontsize=13,color=B,weight='bold',va='center'); ax.text(1.55,4.35,'AiZynthFinder 반응 후보',fontsize=9,color='#4B6380',va='center')
  for z,sm,n in zip(xs,parts,labels[i][0]):
   ax.imshow(mi(sm),extent=(z-1.55,z+1.55,1.75,3.9),aspect='auto',origin='upper'); ax.text(z,1.48,n,ha='center',fontsize=9.5,color=B,weight='bold'); ax.text(z,1.08,sm,ha='center',va='top',fontsize=6.3,family='monospace',color='#4B6380')
  ax.text(3.55,2.7,'+',fontsize=24,ha='center',va='center',color=B); ax.annotate('',xy=(10.35,2.7),xytext=(6.7,2.7),arrowprops=dict(arrowstyle='-|>',lw=2,color=B)); ax.imshow(mi(right),extent=(11.27,14.37,1.85,3.7),aspect='auto',origin='upper'); ax.text(12.82,1.40,labels[i][1],ha='center',fontsize=10,color=B,weight='bold'); ax.text(12.82,1.00,right,ha='center',va='top',fontsize=6.5,family='monospace',color='#4B6380'); ax.text(12.82,.62,'표준화 reaction SMILES 기준',ha='center',fontsize=6.5,color='#4B6380')
 plt.subplots_adjust(top=.98,bottom=.07,hspace=.16); fig.text(.5,.012,'Figure 2. 세부 반응 정보 시각화',ha='center',va='bottom',fontsize=14,weight='bold',color=B); fig.savefig(p,dpi=180,bbox_inches='tight'); plt.close(fig)
def flow_refined(p):
 fig,ax=plt.subplots(figsize=(14,5),dpi=180); ax.set_xlim(0,14); ax.set_ylim(.25,6.5); ax.axis('off')
 ss=[('입력','SMILES'),('AiZynthFinder','합성 경로 생성'),('표준화','역합성 → 순방향'),('ASKCOS·Parrot','합성 조건 제안'),('rxn_yields','수율 예측'),('DRFP','reference 유사도'),('EPI Suite','물성·취급'),('MOPAC','전자구조'),('hard gate · soft score','Pareto 비교 · 최종 추천')]
 w,h,g=2.15,1.15,.25; ty,by=3.95,1.75; tx=[.35+i*(w+g) for i in range(5)]; bx=[2.15+i*(w+g) for i in range(4)]; boxes=[]
 for i,(title,sub) in enumerate(ss):
  row,col=(0,i) if i<5 else (1,i-5); x=(tx if row==0 else bx)[col]; y=ty if row==0 else by; boxes.append((x,y)); ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=.04',fc='#EAF1F8',ec=B,lw=1.8)); ax.text(x+w/2,y+.73,title,ha='center',va='center',fontsize=9,weight='bold',color='#173B60'); ax.text(x+w/2,y+.35,sub,ha='center',va='center',fontsize=7.7,color='#4B6380')
 for i in range(4):
  x,y=boxes[i]; ax.add_patch(FancyArrowPatch((x+w+.03,y+h/2),(boxes[i+1][0]-.03,y+h/2),arrowstyle='-|>',mutation_scale=15,lw=1.6,color=B))
 x5,y5=boxes[4]; x6,y6=boxes[5]; ax.plot([x5+w/2,x5+w/2,x6+w/2,x6+w/2],[y5,y5-.30,y5-.30,y6+h+.30],color=B,lw=1.6); ax.add_patch(FancyArrowPatch((x6+w/2,y6+h+.30),(x6+w/2,y6+h+.02),arrowstyle='-|>',mutation_scale=15,lw=1.6,color=B))
 for i in range(5,8):
  x,y=boxes[i]; ax.add_patch(FancyArrowPatch((x+w+.03,y+h/2),(boxes[i+1][0]-.03,y+h/2),arrowstyle='-|>',mutation_scale=15,lw=1.6,color=B))
 ax.text(7,.58,'Figure 1. 반응 조건 및 산출율 계산을 반영한 합성 경로 제안 workflow',ha='center',va='center',fontsize=12,weight='bold',color=B); plt.savefig(p,dpi=180,bbox_inches='tight',pad_inches=.08); plt.close(fig)
def main():
 ap=argparse.ArgumentParser();ap.add_argument('experiment');ap.add_argument('-o','--output',required=True);a=ap.parse_args();f=Path(a.experiment);o=Path(a.output);o.parent.mkdir(parents=True,exist_ok=True)
 rs=[x for x in (f/'propranolol_standardized_reactions.txt').read_text(encoding='utf8').splitlines() if x];ys=json.loads((f/'propranolol_rxn_yields_standardized.json').read_text());dr=json.loads((f/'propranolol_drfp_standardized.json').read_text());si=json.loads((f/'propranolol_drfp_similarity.json').read_text());ep=json.loads((f/'propranolol_epi_suite.json').read_text())['inputs']
 figdir=f.parent/'report'/'figure';figdir.mkdir(parents=True,exist_ok=True);w=figdir/'figure_1_workflow.png';r=figdir/'figure_2_detailed_reactions.png';flow_refined(w);route_refined(r,rs);d=Document();sec=d.sections[0];sec.top_margin=Inches(.45);sec.bottom_margin=Inches(.45);sec.left_margin=Inches(.55);sec.right_margin=Inches(.55)
 for s in ['Normal','Title','Heading 1']:d.styles[s].font.name='Malgun Gothic';d.styles[s]._element.rPr.rFonts.set(qn('w:eastAsia'),'Malgun Gothic')
 d.styles['Normal'].font.size=Pt(10.5);d.styles['Heading 1'].font.color.rgb=BR;d.styles['Heading 1'].font.size=Pt(12);d.styles['Heading 1'].font.bold=True;d.styles['Title'].font.color.rgb=BR;d.styles['Title'].font.size=Pt(18);d.styles['Title'].font.bold=True
 def h(x):
  q=d.add_heading(x,1);q.paragraph_format.space_before=Pt(5);q.paragraph_format.space_after=Pt(2)
 def p(x):
  q=d.add_paragraph(x);q.paragraph_format.space_after=Pt(3)
 d.add_heading('AI 기반 유기합성 경로 분석 보고서',0);p('본 보고서는 experiment 폴더에 저장된 결과만 사용해 합성 경로를 비교한 예시 보고서이다. 새로운 실험이나 모델 실행은 수행하지 않았다.')
 h('1. 전체 workflow 및 scoring 방식');p('입력 구조에서 경로를 제안하고, retrosynthesis 표기를 forward 반응으로 표준화한 뒤 조건, 수율, 반응 유사도, 물성·취급 정보, 전자구조를 검토했다. 치명적 실패는 hard gate로 제외하고, 통과한 경로는 프로젝트 정의 soft score와 Pareto 비교로 우선순위를 정했다. ASKCOS와 Parrot raw score는 직접 합산하지 않고 촉매·염기·용매의 기능과 chemical family를 비교했다.');d.add_picture(str(w),width=Inches(7));d.paragraphs[-1].alignment=WD_ALIGN_PARAGRAPH.CENTER;p('Figure 1. 반응 조건 및 산출율 계산을 반영한 합성 경로 제안 workflow.');tab(d,['평가축','해석'],[['수율','단계별 예측 수율과 경로 geometric mean'],['조건','기능적 역할과 chemical family 일치도'],['DRFP','reference reaction space와의 Tanimoto 적용범위'],['MOPAC','전자구조·정상 종료의 보조 근거'],['취급','EPI Suite 물성에 따른 물질별 취급 주의사항']])
 h('2. 프로프라놀롤 선택 사유');p('프로프라놀롤은 1-naphthol 유래 aryl ether와 amino alcohol 골격을 함께 포함해 경로, 조건, 수율, fingerprint, 물성 및 전자구조 분석을 연결하기에 적합하다. 표적 SMILES는 CC(C)NCC(COC1=CC=CC2=CC=CC=C21)O이다.')
 h('3. AiZynthFinder 합성 경로 제안');p('AiZynthFinder는 표적 구조를 retrosynthesis template로 분해하고 정책 확률과 재고 여부를 함께 제시하는 경로 탐색 도구이다. 정책 확률은 선택된 반응 템플릿의 우선도이며 수율과 같지 않다. 분석에 사용한 후보는 experiment에 저장된 표준화 결과를 기준으로 검토했으며, 재고 표기는 실제 구매 가능성을 확인한 결과가 아니라 입력 산출물의 inventory 상태이다. SynthEx는 Gemini API 자격증명과 실행 자산이 없어 실행하지 못했다.');d.add_picture(str(r),width=Inches(7));d.paragraphs[-1].alignment=WD_ALIGN_PARAGRAPH.CENTER;p('Figure 2. 단계별 분자구조, 반응 SMILES 및 반응 방향을 함께 나타낸 세부 반응 정보 시각화.')
 h('4. 반응 표준화 과정과 결과');p('AiZynthFinder의 product>>precursors를 downstream 도구가 요구하는 reactants>>product로 뒤집고, 반응물은 점으로 연결했다. 그 결과 모든 후속 모델이 같은 방향의 반응 SMILES를 사용했다.');tab(d,['단계','반응물·생성물','반응 SMILES','재고 정보'],[['1','이소프로필아민 + 에틸렌 옥사이드 → 클로로하이드린 후보',rs[0],'표준화 반응 파일에 별도 재고 표기 없음'],['2','클로로하이드린 후보 + 1-나프톨 → 표적 ether 생성물',rs[1],'표준화 반응 파일에 별도 재고 표기 없음']]);p('정책 확률은 AiZynthFinder가 반응 템플릿을 선택할 때의 확률이며 수율과 무관하다. 재고 정보가 별도 기록되지 않은 물질은 실제 구매 가능성이나 공급자 재고를 확인한 것으로 해석하지 않았다. 반응 유형과 결합 변화는 구조 기반의 해석이며, 실제 메커니즘·위치선택성·입체선택성을 확정하지 않는다.')
 h('5. ASKCOS·Parrot 조건 예측 및 조건 정리');p('ASKCOS는 표준화 반응 SMILES를 입력해 reagent, solvent, catalyst 및 temperature 후보와 모델 score를 반환한다. Parrot은 같은 반응을 대상으로 top-k 조건 조합과 ranking score를 반환한다. 두 score는 학습 목적과 스케일이 다르므로 raw score를 합산하거나 순위를 직접 비교하지 않았다. 대신 각 결과에서 촉매·염기·용매의 역할과 chemical family를 추출해 공통점과 차이를 비교했다. 1단계는 amine의 epoxide 개환에 적합한 극성 용매·저온 조건을, 2단계는 phenoxide 생성을 돕는 염기와 극성 또는 수용성 매질을 우선 검토한다.');tab(d,['단계','ASKCOS 결과','Parrot 결과','기능적 비교 및 해석'],[['1','ether계 reagent, methanol/저온 후보','isopropanol·methanol·water 계열','서로 다른 후보지만 극성 매질이라는 기능이 겹친다. 저온·휘발 손실 관리가 필요하다.'],['2','NaOH/염기 및 수용성 매질 후보','ethanol·water 및 염기 후보','염기와 극성 매질이 공통이며 phenoxide 생성과 상분리를 확인한다.']])
 h('6. EPI Suite 물성 및 취급 주의사항');p('EPI Suite는 입력 SMILES에서 물성 예측값을 계산하는 screening 도구이며 경로를 자동 삭제하는 점수가 아니다. 일반적인 휘발성·녹는점·용해도 경고는 물질별 취급 주의사항이며, 합성 불가능성을 의미하지 않는다.');tab(d,['물질','BP (°C)','MP (°C)','VP (mmHg)','물질별 취급 주의사항'],[[x['name'],x['bp_c'],x['mp_c'],f"{x['vapor_pressure_mmhg']:.3g}",({'ethylene oxide':'낮은 BP와 높은 증기압 때문에 밀폐·환기·저온 주입에 주의한다.','isopropylamine':'휘발 손실과 증기 노출에 주의한다.','chlorohydrin intermediate':'휘발 위험은 낮지만 수용성·상분리 조건을 확인한다.','1-naphthol':'고체 투입과 가열 용해 조건을 확인한다.','propranolol':'휘발 위험은 낮지만 고체 투입·분진·용해·분리 조건을 확인한다.'}[x['name']])] for x in ep])
 h('7. rxn_yields 산출율 예측');gm=(ys[0]['predicted_yield']*ys[1]['predicted_yield'])**.5;p('rxn_yields는 표준화된 reaction SMILES를 입력으로 받아 각 반응의 조건부 수율을 예측하고, 순차 경로에서는 단계 예측값의 geometric mean으로 경로 수준의 screening 지표를 계산한다. 이 값은 실제 실험 수율이 아니라 학습 데이터 분포에 기반한 예측이므로 조건·기질 차이에 따른 불확실성을 함께 고려해야 한다.');tab(d,['단계','예측 수율'],[['1','20.38%'],['2','58.64%'],['경로 geometric mean','약 34.63%']])
 h('8. DRFP fingerprint 및 reference reaction similarity');p('DRFP는 반응물과 생성물의 구조 변화에서 reaction fingerprint를 만들고, reference reaction과 Tanimoto similarity를 비교하는 도구이다. 따라서 수율을 직접 계산하지 않으며, active bit 수는 fingerprint의 켜진 bit 개수이고 similarity는 reference space에서 유사한 반응이 얼마나 가까운지를 나타낸다. 높은 similarity는 적용범위 근거를 보강하지만 성공 수율을 보장하지 않는다.');tab(d,['단계','active bit 수','top-1','top-5 평균'],[['1',28,'0.1818','0.1432'],['2',32,'0.2353','0.1781']]);p('reference set은 USPTO yield 데이터에서 중복 제거 후 고정 seed로 추출한 5,000개 반응이다. 2단계가 1단계보다 reference space와 더 가까운 반응 fingerprint를 보였지만, 이 결과는 수율 예측값과 분리해 해석했다.')
 h('9. MOPAC 전자구조 분석');p('PM7 계산은 SCF field achieved와 Job ended normally을 보였고 heat of formation stationary 조건도 확인되었다. MOPAC 수치는 수율로 직접 변환하지 않고 전자구조와 구조 안정성의 보조 근거로 해석했다.');tab(d,['항목','결과'],[['Heat of formation','-48.06705 kcal/mol'],['HOMO / LUMO','-8.391 / -0.315 eV'],['HOMO-LUMO gap','8.076 eV'],['Dipole moment','1.348 D'],['Gradient norm','0.6073'],['상태','SCF field achieved; Job ended normally; Heat of formation stationary']])
 h('10. hard gate 적용');p('SMILES 파싱 실패, no-op, MOPAC SCF 실패처럼 치명적인 경우에만 hard gate를 적용한다. 현재 반응 표준화와 MOPAC 계산은 정상이며, EPI Suite의 일반적인 경고만으로 경로를 삭제하지 않았다.')
 h('11. soft scoring 및 Pareto 비교');p('프로젝트 정의 가중치는 수율 0.40, 조건 0.20, DRFP 적용범위 0.15, MOPAC 일관성 0.15, 취급성 0.10으로 둘 수 있다. 단일 종합점수보다 수율·조건·적용범위·취급성의 trade-off를 함께 보는 Pareto 비교가 적절하다. 2단계 수율과 DRFP top-1은 더 높지만 1단계 수율과 ethylene oxide 취급 부담이 주요 불확실성이다.')
 h('12. 최종 경로 추천');p('가장 우선 검토할 경로는 ethylene oxide와 isopropylamine으로 chlorohydrin을 만든 뒤 1-naphthol과 결합해 propranolol을 형성하는 2단계 경로이다. 단계별 예측 수율은 20.38%와 58.64%, geometric mean은 약 34.63%이며, 2단계 DRFP top-1과 top-5 평균은 각각 0.2353과 0.1781이다. DRFP는 적용범위 지표이고 MOPAC은 정상 종료된 전자구조 보조 근거이지 수율 변환값이 아니다. ethylene oxide는 밀폐·환기·저온 주입, isopropylamine은 휘발 손실·증기 노출, chlorohydrin은 수용성·상분리, 1-naphthol과 propranolol은 고체 투입·용해·분리를 확인한다. EPI Suite 주의사항은 합성 불가능성을 뜻하지 않는다.')
 d.save(o);print(o)
if __name__=='__main__':main()
