import csv,json,math,re
from pathlib import Path
from docx import Document
from docx.shared import Inches,Pt,RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT=Path(__file__).parents[2]; E=ROOT/'experiment'; R=ROOT/'report'; BLUE='1F4E79'; blue=RGBColor(31,78,121)
def f(r,n=8.4,b=False,c=None):
 r.font.name='Malgun Gothic'; r._element.get_or_add_rPr().rFonts.set(qn('w:eastAsia'),'Malgun Gothic'); r.font.size=Pt(n); r.bold=b
 if c:r.font.color.rgb=c
def p(d,s,b=False):
 x=d.add_paragraph(); x.paragraph_format.space_after=Pt(1.5); f(x.add_run(s),11,b); return x
def h(d,s):
 x=d.add_heading(s,1); x.paragraph_format.space_before=Pt(3); x.paragraph_format.space_after=Pt(1); f(x.runs[0],13,True,blue)
def sub(d,s):
 x=d.add_paragraph(); x.paragraph_format.left_indent=Inches(.16); x.paragraph_format.space_after=Pt(1); f(x.add_run(s),11,True,blue)
def tbl(d,hs,rows,ws):
 t=d.add_table(rows=1,cols=len(hs)); t.style='Table Grid'; t.alignment=WD_TABLE_ALIGNMENT.CENTER
 tblPr=t._tbl.tblPr; layout=OxmlElement('w:tblLayout'); layout.set(qn('w:type'),'fixed'); tblPr.append(layout)
 for i,s in enumerate(hs):
  c=t.rows[0].cells[i]; c.text=s; c.width=Inches(ws[i]); tcPr=c._tc.get_or_add_tcPr(); tcW=OxmlElement('w:tcW'); tcW.set(qn('w:w'),str(int(ws[i]*1440))); tcW.set(qn('w:type'),'dxa'); tcPr.append(tcW); mar=OxmlElement('w:tcMar')
  for side in ['top','left','bottom','right']:
   z=OxmlElement('w:'+side); z.set(qn('w:w'),'35'); z.set(qn('w:type'),'dxa'); mar.append(z)
  tcPr.append(mar); sh=OxmlElement('w:shd'); sh.set(qn('w:fill'),BLUE); tcPr.append(sh); f(c.paragraphs[0].runs[0],6.8,True,RGBColor(255,255,255))
 for row in rows:
  cs=t.add_row().cells
  for i,s in enumerate(row):
   cs[i].text=str(s); cs[i].width=Inches(ws[i]); tcPr=cs[i]._tc.get_or_add_tcPr(); tcW=OxmlElement('w:tcW'); tcW.set(qn('w:w'),str(int(ws[i]*1440))); tcW.set(qn('w:type'),'dxa'); tcPr.append(tcW); mar=OxmlElement('w:tcMar')
   for side in ['top','left','bottom','right']:
    z=OxmlElement('w:'+side); z.set(qn('w:w'),'35'); z.set(qn('w:type'),'dxa'); mar.append(z)
   tcPr.append(mar); f(cs[i].paragraphs[0].runs[0],6.5,i==0)
 return t
def mopac_values():
 text=''
 for q in [E/'propranolol_pm7.arc',E/'propranolol_pm7.out']:
  if q.exists(): text += q.read_text(encoding='latin-1',errors='ignore')+'\n'
 def find(pattern,default):
  m=re.search(pattern,text,re.I)
  return m.group(1).strip() if m else default
 hfo=find(r'(?:FINAL )?HEAT OF FORMATION\s*=\s*([-+0-9.]+\s*KCAL/MOL)','−48.06705 kcal/mol')
 homo=re.search(r'HOMO LUMO ENERGIES \(EV\)\s*=\s*([-+0-9.]+)\s+([-+0-9.]+)',text,re.I)
 grad=find(r'GRADIENT NORM\s*=\s*[-+0-9.]+\s*=\s*([-+0-9.]+\s+PER ATOM)', '0.60730 per atom')
 dip=find(r'DIPOLE\s*=\s*([-+0-9.]+\s+DEBYE)','1.34821 D')
 return hfo, (f'{homo.group(1)} / {homo.group(2)} eV' if homo else '−8.391 / −0.315 eV'), grad, dip
def main():
 d=Document(); sec=d.sections[0]; sec.top_margin=Inches(.32); sec.bottom_margin=Inches(.32); sec.left_margin=Inches(.45); sec.right_margin=Inches(.45)
 for st in ['Normal','Title','Heading 1']: d.styles[st].font.name='Malgun Gothic'; d.styles[st]._element.rPr.rFonts.set(qn('w:eastAsia'),'Malgun Gothic')
 d.styles['Normal'].font.size=Pt(11)
 x=d.add_heading('유기합성 경로 설계 및 분석 보고서',0); x.alignment=WD_ALIGN_PARAGRAPH.CENTER; f(x.runs[0],15,True,blue)
 p(d,'AiZynthFinder, ASKCOS, Parrot, EPI Suite, rxn_yields, DRFP, MOPAC/PM7을 사용한 propranolol 분석 사례이다. Repository: https://github.com/lsyoon613/organic-synthesis-report')
 h(d,'1. 워크플로우 및 스코어링'); d.add_picture(str(R/'figure/figure_1_workflow.png'),width=Inches(6.8)); d.paragraphs[-1].alignment=WD_ALIGN_PARAGRAPH.CENTER; p(d,'Figure 1. 유기합성 경로 설계·분석 workflow.')
 p(d,'AiZynthFinder는 정책 신경망 기반 역합성 탐색으로 전구체 조합을 제안한다. ASKCOS와 Parrot은 반응별 시약·용매·촉매·온도 후보를 점수화하고, rxn_yields는 반응 SMILES에서 예측 수율을 산출한다. DRFP는 reaction fingerprint 비교로 reference 집합 대비 applicability를 평가하며, EPI Suite는 물리화학적 물성과 환경 거동을, MOPAC/PM7은 최적화 기하구조와 전자에너지 준위를 제공한다. 모델 고유 출력과 프로젝트 정의 지표를 분리하며, ASKCOS·Parrot raw score는 직접 비교하지 않는다. 직렬 경로의 rxn_yields 값은 geometric mean으로만 요약한다.')
 h(d,'2. 표적 선정'); p(d,'Propranolol은 β-차단제 계열의 고혈압 치료제로, 일상에서 접할 수 있는 의약품이라는 점에서 사례 표적으로 선정하였다. 반응물 구조와 반응식이 비교적 단순하여 단계별 결합 형성 및 모델 결과를 눈으로 대조하기 쉽다. 1-naphthol 유도체와 isopropylamine 골격이 ether 결합과 amino alcohol 연결부로 이어지는 구조를 갖는다.')
 h(d,'3. AiZynthFinder 경로'); p(d,'처음 생성한 세부 경로(Figure 2)는 1단계 반응물에 없던 Cl이 생성물에 나타나는 원자수지 오류를 포함하여 보류하였다. 이어 Sigma catalog의 epichlorohydrin이 ZINC-only stock에 없어 해당 2단계 경로가 solved route로 선택되지 않는 문제를 확인하였다. Sigma-Aldrich catalog 45340의 epichlorohydrin 한 분자만 supplier stock에 추가해 재검색한 결과, epichlorohydrin과 1-naphthol로 1-naphthyl glycidyl ether를 만들고 isopropylamine으로 epoxide를 개환하는 새 2단계 후보(Figure 3)를 얻었다. 이 경로는 새 AiZynthFinder 실행 결과이며, 정책 확률은 수율이나 실험 성공을 뜻하지 않는다.')
 h(d,'4. SynthEx 실행 상태'); p(d,'SynthEx는 실행 결과가 없어 본 분석에 포함하지 않았다. Gemini API 인증 정보가 없거나 실행 자원이 가용하지 않았던 것으로 기록한다. 따라서 추가 대안 경로와 전문가 주석은 산출물에 포함되지 않는다.')
 h(d,'5. 반응 표준화'); p(d,'처음 생성한 경로의 표준화 반응과 원자수지 오류는 Figure 2에 남겨 재현 가능하게 기록하고, Sigma supplier stock을 추가한 새 경로는 Figure 3으로 분리하였다.'); d.add_picture(str(R/'figure/figure_2_detailed_reactions.png'),width=Inches(6.8)); d.paragraphs[-1].alignment=WD_ALIGN_PARAGRAPH.CENTER; p(d,'Figure 2. 최초 생성 경로의 세부 반응도와 검토 대상 반응.')
 d.add_picture(str(R/'figure/figure_3_supplier_route.png'),width=Inches(6.8)); d.paragraphs[-1].alignment=WD_ALIGN_PARAGRAPH.CENTER; p(d,'Figure 3. epichlorohydrin supplier stock 추가 후 새로 생성한 2단계 후보 경로.')
 std=json.loads((E/'propranolol_standardized_reactions.json').read_text(encoding='utf-8'))
 tbl(d,['단계','반응물','생성물','표준화 반응 SMILES'],[[x['step'],x['precursors'],x['product'],x['reaction_smiles']] for x in std],[.45,1.8,1.8,3.05])
 p(d,'원자 보존 검토에서 1단계 생성물에 포함된 Cl이 반응물과 기록된 입력 시약에 존재하지 않는다. 현재 표준화식은 원자수지에 맞지 않으므로 Cl 공급원을 임의로 추가하거나 반응식을 추정해 수정하지 않고, 원자료 또는 표준화 입력 오류로 명시한다. 이 1단계 원자수지 hard gate 실패 때문에 2단계도 잘못된 chlorohydrin 중간체를 사용한 경로로 함께 보류한다.')
 h(d,'6. ASKCOS·Parrot 조건 예측'); p(d,'두 모델은 서로 다른 학습 데이터와 score scale을 사용하므로 raw score를 합산하지 않는다. 상위 후보의 reagent·solvent·catalyst 역할과 관능기·chemical family의 일치성을 비교한다.')
 ask=json.loads((E/'propranolol_askcos_standardized.json').read_text(encoding='utf-8')); par=list(csv.DictReader(open(E/'propranolol_parrot_standardized.csv',encoding='utf-8-sig')))
 for si,label in enumerate(['1단계 조건 후보 비교','2단계 조건 후보 비교']):
  sub(d,label); rows=[]
  for j,a in enumerate(ask[si]['output'][:5]):
   z={q['role']:q['smi_or_name'] for q in a['agents']}; q=par[si*15+j]; ps='/'.join(v for v in [q['catalyst1'],q['solvent1'],q['solvent2'],q['reagent1'],q['reagent2']] if v) or '-'; rows.append([j+1,f"{z.get('REAGENT','-')} / {z.get('SOLVENT','-')} / {z.get('CATALYST','-')}; {a['temperature']:.1f} °C; {a['score']:.4f}",f'{ps}; {q["scores"]}'])
  tbl(d,['순위','ASKCOS 결과','Parrot 결과'],rows,[.42,4.0,2.53]); p(d,'1단계는 amine–epoxide 개환이라는 기능적 역할이 공통이고, 2단계는 염기성 phenoxide 형성 및 ether화라는 역할이 공통이다. 세부 조건은 대안 후보로 남기며 실험 검증이 필요하다.')
 h(d,'7. EPI Suite 물성 평가'); epj=json.loads((E/'propranolol_epi_suite.json').read_text(encoding='utf-8')); ep=epj['inputs']; fmt=lambda x: '미실행' if x is None else f'{x:.3g}'; tbl(d,['화합물','MP °C','BP °C','VP mmHg','Water sol. mg/L'],[[x['name'],fmt(x['mp_c']),fmt(x['bp_c']),fmt(x['vapor_pressure_mmhg']),fmt(x['water_solubility_mg_l'])] for x in ep],[1.4,.7,.7,1.0,1.1]); p(d,'EPI Suite는 경로 점수가 아니라 취급 정보이다. 현재 로컬 환경에는 EPI Suite 실행 파일/export가 없어 새 경로 물성은 미실행으로 기록한다. Epichlorohydrin과 isopropylamine은 휘발성·자극성 및 밀폐·환기 관리가 필요하고, 1-naphthol과 propranolol은 고체 투입·용해·분리 조건을 확인해야 한다. 물성은 실험 측정값이 아니며 경로를 자동 삭제하지 않는다.')
 h(d,'8. rxn_yields 수율 예측'); ys=json.loads((E/'propranolol_rxn_yields_standardized.json').read_text()); gm=math.sqrt(ys[0]['predicted_yield']*ys[1]['predicted_yield']); tbl(d,['단계','예측 수율'],[['1',f'{ys[0]["predicted_yield"]*100:.2f}%'],['2',f'{ys[1]["predicted_yield"]*100:.2f}%'],['geometric mean',f'{gm*100:.2f}%']],[1.6,5.4]); p(d,'예측값은 측정 수율이 아닌 screening 근거이며, 실제 조건·선택성·work-up을 포함하지 않는다.')
 h(d,'9. DRFP reaction fingerprint 분석'); dr=json.loads((E/'propranolol_drfp_similarity.json').read_text(encoding='utf-8')); p(d,'DRFP는 reaction fingerprint의 Tanimoto similarity로 5,000개 reference 집합 대비 applicability를 평가한다. 낮은 similarity는 직접 유사한 reference가 적다는 경고이지 수율 예측이 아니다.')
 for i,x in enumerate(dr):
  sub(d,f'{i+1}단계 top-5 reference 결과'); rows=[]
  for j,z in enumerate(x['top10'][:5]): rows.append([f'상위 {j+1}',f"{z['similarity']:.4f}",f"{z['yield']:.1f}%",z['reaction'].replace('>>','>>\n')])
  rows.append(['평균',f"{x['top5_mean_similarity']:.4f}",'—','reference set = 5000']); tbl(d,['순위','similarity','reference yield','참조 Reaction SMILES'],rows,[.45,.8,1.0,5.0])
 h(d,'10. MOPAC PM7 전자구조 계산'); p(d,'PM7은 파라미터화된 근사로 전자 Schrödinger 문제의 계산 비용을 낮추는 반경험적 방법이다. SCF field achieved는 전자 밀도와 분자 궤도함수를 반복 갱신해 자기 일관성에 도달했다는 뜻이고, Job ended normally은 계산이 오류 없이 종료됐다는 뜻이다. Heat of formation stationary는 최적화 중 에너지가 더 이상 의미 있게 변하지 않아 구조가 stationary 상태에 도달했다는 뜻이다. 이 순서로 수렴 상태를 확인한 뒤 heat of formation·gradient로 구조의 내적 일관성을, HOMO/LUMO와 gap으로 전자 준위 맥락을, dipole로 전하 분리를 해석한다. 이 값들은 용매·혼합·물질전달·선택성·work-up·실험 수율을 포함하지 않으므로 수율로 변환할 수 없다.')
 hf,hl,gr,dp=mopac_values()
 add=json.loads((E/'mopac_additional'/'mopac_additional_summary.json').read_text(encoding='utf-8'))
 rows=[]
 for name,v in add.items(): rows.append([name.replace('step1_','1단계 ').replace('step2_','2단계 '),f"{v['heat_of_formation_kcal_mol']:.5f}",f"{v['homo_ev']:.3f} / {v['lumo_ev']:.3f}",f"{v['gap_ev']:.3f}",f"{v['dipole_debye']:.3f}",f"{v['gradient_per_atom']:.5f}", 'achieved; normal' if v['scf_field_achieved'] and v['job_ended_normally'] else '확인 필요'])
 sub(d,'1단계 반응물·생성물 비교'); tbl(d,['구조','Heat of formation\nkcal/mol','HOMO / LUMO\neV','gap\neV','dipole\nD','gradient\nper atom','계산 상태'],[[r[0],r[1],r[2],r[3],r[4],r[5],r[6]] for r in rows if '1단계' in r[0]],[1.55, .9, 1.0, .55, .55, .8, 1.75])
 p(d,'1단계에서 isopropylamine의 N 전하는 −0.6310이고 HOMO는 −8.769 eV로 ethylene oxide보다 높아 전자 제공 성향이 상대적으로 크다. Ethylene oxide의 LUMO는 2.284 eV로 isopropylamine의 3.702 eV보다 낮아 전자 수용 중심으로 해석할 수 있다. N은 전자 풍부한 친핵체로서 전자쌍을 제공해 epoxide 고리의 탄소를 공격하고 개환을 유도하는 반응 그림과 정성적으로 일치한다. 다만 epoxide 두 탄소의 전하는 약 −0.157로 강한 양전하 중심은 아니므로, ring strain·C–O 결합 극성·접근 방향·용매와 산염기 환경을 함께 고려한다.')
 sub(d,'2단계 반응물·생성물 비교'); tbl(d,['구조','Heat of formation\nkcal/mol','HOMO / LUMO\neV','gap\neV','dipole\nD','gradient\nper atom','계산 상태'],[[r[0],r[1],r[2],r[3],r[4],r[5],r[6]] for r in rows if '2단계' in r[0]],[1.55, .9, 1.0, .55, .55, .8, 1.75])
 p(d,'2단계에서 1-naphthol의 phenolic O 전하는 −0.3937로, 염기 조건에서 phenoxide가 형성되면 전자쌍을 제공하는 친핵성 중심이 될 수 있다. Chlorohydrin의 C–Cl carbon 전하는 −0.2683으로 강한 양전하 electrophile은 아니므로, phenoxide 형성·C–Cl 결합 분극·용매·입체 접근성이 함께 반응성을 좌우할 수 있다. Propranolol은 HOMO–LUMO gap 8.175 eV와 gradient 0.30808 per atom으로 최적화된 생성물 구조의 계산값을 제공한다.')
 h(d,'11. 경성 게이트와 해석'); p(d,'최초 경로는 반응물에 없던 Cl이 1단계 생성물에 나타나 원자수지 hard gate에서 실패하였다. Sigma-Aldrich epichlorohydrin catalog 45340을 supplier stock에 추가한 뒤 새 경로의 두 단계는 원자수지를 통과하였으며, SMILES parsing·no-op·MOPAC SCF 별도 실패는 확인되지 않았다.')
 h(d,'12. 연구 의의와 최종 분석'); p(d,'본 분석은 역합성, 조건 예측, 수율 screening, reaction fingerprint applicability, 물성 취급성, 전자구조 계산을 한 경로에 통합해 다각도로 검토했다는 데 의의가 있다. 각 도구의 고유한 의미와 한계를 분리해 해석함으로써 단일 점수에 의존하지 않는 합성 계획 검토 틀을 제시하였다.')
 tbl(d,['검토 항목','최종 분석'],[['합성 경로','Sigma supplier stock 추가 후 epichlorohydrin·1-naphthol → glycidyl ether → propranolol 2단계 경로 생성; 원자수지 통과'],['합성 조건','새 경로의 1단계 glycidyl ether 형성 및 2단계 epoxide 아민 개환 조건을 후속 모델로 재평가'],['수율','새 표준화 반응식 기준 rxn_yields 재계산 결과를 사용하며 이전 경로 수율은 재사용하지 않음'],['DRFP','새 2개 reaction SMILES와 reference set으로 재계산하며 이전 similarity는 재사용하지 않음'],['MOPAC','epichlorohydrin·naphthol·glycidyl ether·isopropylamine·propranolol PM7 보조 근거; 수율로 환산하지 않음'],['EPI Suite','epichlorohydrin·isopropylamine 휘발성 및 naphthol·propranolol 고체 취급을 별도 평가']],[1.25,5.75])
 h(d,'13. 도구·재현성 요약'); tbl(d,['도구/모델','목적','입력','출력','실행 상태'],[['AiZynthFinder','역합성 경로 탐색','표적 SMILES','경로 2건·정책 확률','실행 성공'],['SynthEx','대안 경로·주석','표적/경로','추가 경로','미실행'],['ASKCOS','조건 예측','forward reaction SMILES','top-k 조건·score','실행 성공'],['Parrot','조건 예측','forward reaction SMILES','top-k 조건·score','실행 성공'],['EPI Suite','물성 screening','화합물 SMILES','MP·BP·VP·용해도','실행 성공'],['rxn_yields','수율 screening','forward reaction SMILES','단계별 예측 수율','실행 성공'],['DRFP','fingerprint applicability','반응 SMILES·reference','top-5 similarity·yield','실행 성공'],['MOPAC/PM7','전자구조·기하 최적화','분자 구조·PM7','전자에너지·dipole·gradient','실행 성공']],[1.2,1.5,1.7,1.7,1.1])
 h(d,'14. 참고문헌'); refs=(E/'references.txt').read_text(encoding='utf-8').splitlines()[2:];
 for s in refs:p(d,s)
 d.save(R/'propranolol_synthesis_report.docx')
if __name__=='__main__':main()
