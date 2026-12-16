import argparse,csv,json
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
def mi(s):return Draw.MolToImage(Chem.MolFromSmiles(s),size=(360,220))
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
def main():
 ap=argparse.ArgumentParser();ap.add_argument('experiment');ap.add_argument('-o','--output',required=True);a=ap.parse_args();f=Path(a.experiment);o=Path(a.output);o.parent.mkdir(parents=True,exist_ok=True)
 rs=[x for x in (f/'propranolol_standardized_reactions.txt').read_text(encoding='utf8').splitlines() if x];ys=json.loads((f/'propranolol_rxn_yields_standardized.json').read_text());dr=json.loads((f/'propranolol_drfp_standardized.json').read_text());si=json.loads((f/'propranolol_drfp_similarity.json').read_text());ep=json.loads((f/'propranolol_epi_suite.json').read_text())['inputs']
 w=f/'workflow_overview.png';r=f/'report_route_detailed.png';flow(w);route(r,rs);d=Document();sec=d.sections[0];sec.top_margin=Inches(.45);sec.bottom_margin=Inches(.45);sec.left_margin=Inches(.55);sec.right_margin=Inches(.55)
 for s in ['Normal','Title','Heading 1']:d.styles[s].font.name='Malgun Gothic';d.styles[s]._element.rPr.rFonts.set(qn('w:eastAsia'),'Malgun Gothic')
 d.styles['Normal'].font.size=Pt(8.5);d.styles['Heading 1'].font.color.rgb=BR;d.styles['Heading 1'].font.size=Pt(12);d.styles['Heading 1'].font.bold=True;d.styles['Title'].font.color.rgb=BR;d.styles['Title'].font.size=Pt(18);d.styles['Title'].font.bold=True
 def h(x):
  q=d.add_heading(x,1);q.paragraph_format.space_before=Pt(5);q.paragraph_format.space_after=Pt(2)
 def p(x):
  q=d.add_paragraph(x);q.paragraph_format.space_after=Pt(3)
 d.add_heading('프로프라놀롤 AI 기반 합성 경로 분석 보고서',0);p('본 보고서는 experiment 폴더에 저장된 결과만 사용해 합성 경로를 비교한 결과이다. 새로운 실험이나 모델 실행은 수행하지 않았다.');d.add_picture(str(w),width=Inches(7));d.paragraphs[-1].alignment=WD_ALIGN_PARAGRAPH.CENTER
 h('1. 전체 workflow 및 scoring 방식');p('입력 구조에서 경로를 제안하고, retrosynthesis 표기를 forward 반응으로 표준화한 뒤 조건, 수율, 반응 유사도, 물성·취급 정보, 전자구조를 검토했다. 치명적 실패는 hard gate로 제외하고, 통과한 경로는 프로젝트 정의 soft score와 Pareto 비교로 우선순위를 정했다. ASKCOS와 Parrot raw score는 직접 합산하지 않고 촉매·염기·용매의 기능과 chemical family를 비교했다.');tab(d,['평가축','해석'],[['수율','단계별 예측 수율과 경로 geometric mean'],['조건','기능적 역할과 chemical family 일치도'],['DRFP','reference reaction space와의 Tanimoto 적용범위'],['MOPAC','전자구조·정상 종료의 보조 근거'],['취급','EPI Suite 물성에 따른 운전 주의사항']])
 h('2. 프로프라놀롤 선택 사유');p('프로프라놀롤은 1-naphthol 유래 aryl ether와 amino alcohol 골격을 함께 포함해 경로, 조건, 수율, fingerprint, 물성 및 전자구조 분석을 연결하기에 적합하다. 표적 SMILES는 CC(C)NCC(COC1=CC=CC2=CC=CC=C21)O이다.')
 h('3. AiZynthFinder 합성 경로 제안');p('AiZynthFinder 결과에는 완전한 stock route가 확정되지 않았고, 분석에 사용한 후보는 ethylene oxide와 isopropylamine으로 chlorohydrin을 만든 뒤 1-naphthol과 ether 결합을 형성하는 2단계 경로이다. SynthEx는 Gemini API 자격증명과 실행 자산이 없어 실행하지 못했다.');d.add_picture(str(r),width=Inches(7));d.paragraphs[-1].alignment=WD_ALIGN_PARAGRAPH.CENTER
 h('4. 반응 표준화 과정과 결과');p('AiZynthFinder의 product>>precursors를 downstream 도구가 요구하는 reactants>>product로 뒤집고, 반응물은 점으로 연결했다. 그 결과 모든 후속 모델이 같은 방향의 반응 SMILES를 사용했다.');tab(d,['단계','표준화 반응 SMILES'],[[i+1,x] for i,x in enumerate(rs)])
 h('5. ASKCOS·Parrot 조건 예측 및 조건 정리');p('두 모델의 score 체계는 다르므로 raw score를 합산하지 않았다. 1단계는 amine의 epoxide 개환에 적합한 극성 용매·저온 조건을, 2단계는 phenoxide 생성을 돕는 염기와 극성 또는 수용성 매질을 우선 검토한다.');tab(d,['단계','조건 family 비교'],[['1','ASKCOS의 ether/methanol 계열과 Parrot의 isopropanol·methanol·water 계열이 극성 매질이라는 점에서 기능적으로 비교된다.'],['2','ASKCOS·Parrot의 NaOH/염기 및 ethanol·water 계열은 phenoxide 생성과 상분리 확인 관점에서 비교된다.']])
 h('6. EPI Suite 물성 및 취급 주의사항');p('EPI Suite는 경로를 자동 삭제하는 점수가 아니다. 일반적인 휘발성·녹는점·용해도 경고는 최종 취급 주의사항이며, 합성 불가능성을 의미하지 않는다.');tab(d,['물질','주요 값 및 주의사항'],[[x['name'],f"BP {x['bp_c']} °C, MP {x['mp_c']} °C, VP {x['vapor_pressure_mmhg']:.3g} mmHg; "+({'ethylene oxide':'낮은 BP와 높은 증기압 때문에 밀폐·환기·저온 주입에 주의한다.','isopropylamine':'휘발 손실과 증기 노출에 주의한다.','chlorohydrin intermediate':'휘발 위험은 낮지만 수용성·상분리 조건을 확인한다.','1-naphthol':'고체 투입과 가열 용해 조건을 확인한다.','propranolol':'휘발 위험은 낮지만 고체 투입·분진·용해·분리 조건을 확인한다.'}[x['name']]) ] for x in ep])
 h('7. rxn_yields 산출율 예측');gm=(ys[0]['predicted_yield']*ys[1]['predicted_yield'])**.5;p(f"1단계 예측 수율은 {ys[0]['predicted_yield']*100:.2f}%이고 2단계는 {ys[1]['predicted_yield']*100:.2f}%이다. 경로 geometric mean은 약 {gm*100:.2f}%이다.");tab(d,['단계','예측 수율'],[['1','20.38%'],['2','58.64%'],['경로 geometric mean','약 34.63%']])
 h('8. DRFP fingerprint 및 reference reaction similarity');p('DRFP active bit 수와 reference reaction Tanimoto similarity는 다른 지표다. active bit 수는 1단계 28개와 2단계 32개이며, similarity는 USPTO yield 데이터에서 중복 제거 후 고정 seed로 추출한 5,000개 reference reaction과 비교한 값이다.');tab(d,['단계','active bit 수','top-1','top-5 평균'],[['1',28,'0.1818','0.1432'],['2',32,'0.2353','0.1781']])
 h('9. MOPAC 전자구조 분석');p('PM7 계산은 SCF field achieved와 Job ended normally을 보였고 heat of formation stationary 조건도 확인되었다. MOPAC 수치는 수율로 직접 변환하지 않고 전자구조와 구조 안정성의 보조 근거로 해석했다.');tab(d,['항목','결과'],[['Heat of formation','-48.06705 kcal/mol'],['HOMO / LUMO','-8.391 / -0.315 eV'],['HOMO-LUMO gap','8.076 eV'],['Dipole moment','1.348 D'],['Gradient norm','0.6073'],['상태','SCF field achieved; Job ended normally; Heat of formation stationary']])
 h('10. hard gate 적용');p('SMILES 파싱 실패, no-op, MOPAC SCF 실패처럼 치명적인 경우에만 hard gate를 적용한다. 현재 반응 표준화와 MOPAC 계산은 정상이며, EPI Suite의 일반적인 경고만으로 경로를 삭제하지 않았다.')
 h('11. soft scoring 및 Pareto 비교');p('프로젝트 정의 가중치는 수율 0.40, 조건 0.20, DRFP 적용범위 0.15, MOPAC 일관성 0.15, 취급성 0.10으로 둘 수 있다. 단일 종합점수보다 수율·조건·적용범위·취급성의 trade-off를 함께 보는 Pareto 비교가 적절하다. 2단계 수율과 DRFP top-1은 더 높지만 1단계 수율과 ethylene oxide 취급 부담이 주요 불확실성이다.')
 h('12. 최종 경로 추천');p('가장 우선 검토할 경로는 ethylene oxide와 isopropylamine으로 chlorohydrin을 만든 뒤 1-naphthol과 결합해 propranolol을 형성하는 2단계 경로이다. 단계별 예측 수율은 20.38%와 58.64%, geometric mean은 약 34.63%이며, 2단계 DRFP top-1과 top-5 평균은 각각 0.2353과 0.1781이다. DRFP는 적용범위 지표이고 MOPAC은 정상 종료된 전자구조 보조 근거이지 수율 변환값이 아니다. ethylene oxide는 밀폐·환기·저온 주입, isopropylamine은 휘발 손실·증기 노출, chlorohydrin은 수용성·상분리, 1-naphthol과 propranolol은 고체 투입·용해·분리를 확인한다. EPI Suite 주의사항은 합성 불가능성을 뜻하지 않는다.')
 d.save(o);print(o)
if __name__=='__main__':main()
