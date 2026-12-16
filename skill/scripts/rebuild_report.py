import csv,json
from pathlib import Path
from docx import Document
from docx.shared import Inches,Pt,RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT,WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT=Path(__file__).parents[2]; E=ROOT/'experiment'; OUT=ROOT/'report'/'propranolol_synthesis_report.docx'; BLUE='1F4E79'; blue=RGBColor(31,78,121)
def cell_format(c,fill=None,bold=False,size=8,color=None):
    c.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
    tcPr=c._tc.get_or_add_tcPr(); mar=tcPr.first_child_found_in('w:tcMar')
    if mar is None: mar=OxmlElement('w:tcMar'); tcPr.append(mar)
    for side in ('top','left','bottom','right'):
        e=mar.find(qn('w:'+side))
        if e is None: e=OxmlElement('w:'+side); mar.append(e)
        e.set(qn('w:w'),'55'); e.set(qn('w:type'),'dxa')
    if fill:
        sh=OxmlElement('w:shd'); sh.set(qn('w:fill'),fill); tcPr.append(sh)
    for p in c.paragraphs:
        p.paragraph_format.space_after=Pt(0); p.paragraph_format.space_before=Pt(0)
        for r in p.runs:
            r.font.name='Malgun Gothic'; r._element.rPr.rFonts.set(qn('w:eastAsia'),'Malgun Gothic'); r.font.size=Pt(size); r.bold=bold
            if color:r.font.color.rgb=color
def set_width(c,w):
    c.width=Inches(w); tcPr=c._tc.get_or_add_tcPr(); tcW=tcPr.first_child_found_in('w:tcW')
    if tcW is None: tcW=OxmlElement('w:tcW'); tcPr.append(tcW)
    tcW.set(qn('w:w'),str(int(w*1440))); tcW.set(qn('w:type'),'dxa')
def table(doc,headers,rows,widths):
    t=doc.add_table(rows=1,cols=len(headers)); t.style='Table Grid'; t.alignment=WD_TABLE_ALIGNMENT.CENTER
    for i,h in enumerate(headers): t.rows[0].cells[i].text=h; set_width(t.rows[0].cells[i],widths[i]); cell_format(t.rows[0].cells[i],BLUE,True,8,RGBColor(255,255,255))
    for row in rows:
        cs=t.add_row().cells
        for i,v in enumerate(row): cs[i].text=str(v); set_width(cs[i],widths[i]); cell_format(cs[i],None,i==0,7.5)
    return t
def para(d,text,bold=False):
    p=d.add_paragraph(); p.paragraph_format.space_after=Pt(3); p.paragraph_format.line_spacing=1.02
    r=p.add_run(text); r.font.name='Malgun Gothic'; r._element.rPr.rFonts.set(qn('w:eastAsia'),'Malgun Gothic'); r.font.size=Pt(9.5); r.bold=bold; return p
def heading(d,text,level=1):
    if level==2:
        p=d.add_paragraph(); p.paragraph_format.space_before=Pt(3); p.paragraph_format.space_after=Pt(2); p.paragraph_format.left_indent=Inches(.18)
        r=p.add_run(text); r.font.name='Malgun Gothic'; r._element.rPr.rFonts.set(qn('w:eastAsia'),'Malgun Gothic'); r.font.size=Pt(9.5); r.bold=True; r.font.color.rgb=blue
        return p
    p=d.add_heading(text,level); p.paragraph_format.space_before=Pt(5 if level==1 else 3); p.paragraph_format.space_after=Pt(2); p.paragraph_format.left_indent=Inches(0 if level==1 else .18)
    p.runs[0].font.color.rgb=blue; p.runs[0].font.name='Malgun Gothic'; p.runs[0]._element.rPr.rFonts.set(qn('w:eastAsia'),'Malgun Gothic'); p.runs[0].font.size=Pt(12 if level==1 else 9.5); p.runs[0].bold=True; return p
def conditions(path):
    ask=json.loads((E/'propranolol_askcos_standardized.json').read_text(encoding='utf-8'))
    with open(E/'propranolol_parrot_standardized.csv',encoding='utf-8-sig',newline='') as f: par=list(csv.DictReader(f))
    rows=[]
    for i in range(2):
        a=[]
        for n,x in enumerate(ask[i]['output'][:5],1):
            z={q['role']:q['smi_or_name'] for q in x['agents']}; a.append((n,f"{z.get('REAGENT','—')} / {z.get('SOLVENT','—')} / {z.get('CATALYST','—')}; {x['temperature']:.1f} °C; {x['score']:.4f}"))
        start=i*15
        for n,x in enumerate(par[start:start+5],1): a[n-1]=a[n-1]+(f"{x['catalyst1'] or '—'} / {x['solvent1'] or '—'}{('/'+x['solvent2']) if x['solvent2'] else ''} / {x['reagent1'] or '—'}{('/'+x['reagent2']) if x['reagent2'] else ''}; {x['scores']}",)
        rows.append(a)
    return rows
def main():
    d=Document(); sec=d.sections[0]; sec.top_margin=Inches(.45); sec.bottom_margin=Inches(.45); sec.left_margin=Inches(.55); sec.right_margin=Inches(.55)
    for s in ('Normal','Title','Heading 1','Heading 2'):
        d.styles[s].font.name='Malgun Gothic'; d.styles[s]._element.rPr.rFonts.set(qn('w:eastAsia'),'Malgun Gothic')
    d.styles['Normal'].font.size=Pt(9.5); d.styles['Title'].font.size=Pt(18); d.styles['Title'].font.bold=True; d.styles['Title'].font.color.rgb=blue
    d.add_heading('AI 기반 유기합성 경로 제안 및 다중 지표 분석 보고서',0).alignment=WD_ALIGN_PARAGRAPH.CENTER
    para(d,'본 보고서는 experiment 폴더에 이미 저장된 AiZynthFinder, ASKCOS, Parrot, rxn_yields, DRFP, EPI Suite 및 MOPAC 결과만 사용하여 하나의 합성 경로를 검토한 예시 보고서이다.')
    heading(d,'1. 전체 workflow 및 scoring 방식'); d.add_picture(str(ROOT/'report/figure/figure_1_workflow.png'),width=Inches(7.0)); d.paragraphs[-1].alignment=WD_ALIGN_PARAGRAPH.CENTER; para(d,'Figure 1. 반응 조건 및 산출율 계산을 반영한 합성 경로 제안 workflow')
    para(d,'입력 SMILES에서 AiZynthFinder가 retrosynthesis 경로를 제안하고, 표준화된 순방향 reaction SMILES를 downstream 도구에 전달했다. ASKCOS와 Parrot은 조건 후보를 제안하고, rxn_yields는 단계별 수율을, DRFP는 reference reaction space와의 반응 fingerprint 유사도를, EPI Suite는 물성 및 취급 정보를, MOPAC은 전자구조 정보를 제공했다. Hard gate는 치명적 실패만 제거하며, 이번 experiment에는 비교할 독립 경로가 하나이므로 임의의 경로 간 Pareto 순위나 종합 score는 계산하지 않았다.')
    table(d,['평가축','해석'],[['수율','단계별 예측 수율과 경로 geometric mean'],['조건','촉매·염기·용매의 기능적 역할과 chemical family'],['DRFP','reference reaction과의 Tanimoto similarity 및 active bit'],['MOPAC','전자구조와 계산 정상 종료 여부'],['취급','물질별 BP·MP·VP·용해도 기반 주의사항']], [1.0,6.0])
    heading(d,'2. 프로프라놀롤 선택 사유'); para(d,'프로프라놀롤은 aryl ether 결합과 amino alcohol 골격을 함께 포함하므로 역합성 경로, 반응 조건, 수율, 반응 fingerprint, 물성 및 전자구조 결과를 한 경로 안에서 종합적으로 검토하기에 적절한 예시 표적이다.')
    heading(d,'3. AiZynthFinder 합성 경로 제안'); para(d,'AiZynthFinder는 최종 구조를 retrosynthesis template로 분해해 후보 경로를 생성했다. 선택한 경로는 두 단계로 구성되며, 1단계는 Isopropylamine과 Ethylene oxide로 Chlorohydrin candidate를 만들고, 2단계는 이를 1-Naphthol과 결합해 Target ether product를 형성한다. 정책 확률은 반응 template 선택 지표이며 수율과 동일하지 않다.')
    d.add_picture(str(ROOT/'report/figure/figure_2_detailed_reactions.png'),width=Inches(7.0)); d.paragraphs[-1].alignment=WD_ALIGN_PARAGRAPH.CENTER; para(d,'Figure 2. 세부 반응 정보 시각화')
    table(d,['단계','반응물 + 반응물 → 생성물','표준화 SMILES'],[['1','Isopropylamine + Ethylene oxide → Chlorohydrin candidate','CC(C)N.C1CO1>>CC(C)NCC(O)CCl'],['2','Chlorohydrin candidate + 1-Naphthol → Target ether product','CC(C)NCC(O)CCl.Oc1cccc2ccccc12>>CC(C)NCC(O)COc1cccc2ccccc12']], [0.55,3.35,3.1])
    heading(d,'4. SynthEx 미실행 사유'); para(d,'SynthEx는 Gemini API 자격 증명과 실행에 필요한 자산을 사용할 수 없어 실행하지 않았다. 따라서 SynthEx 결과를 다른 도구의 결과로 대체하지 않았다.')
    heading(d,'5. 반응 표준화 과정과 결과'); para(d,'AiZynthFinder가 출력한 product>>precursors 표기를 downstream 도구가 사용하는 reactants>>product로 뒤집고, 각 단계의 반응물 순서를 정리한 뒤 SMILES 파싱을 확인했다. 이후 ASKCOS, Parrot, rxn_yields, DRFP에 동일한 순방향 반응 표현을 사용했다.')
    heading(d,'6. ASKCOS·Parrot 조건 예측 및 조건 정리'); para(d,'두 모델은 score 체계와 조건 표현 방식이 달라 raw score를 합산하지 않았다. 아래 표에서 ASKCOS score와 Parrot score는 각 모델 내부 ranking 값으로만 읽고, 최종 비교는 기능적 역할과 chemical family를 기준으로 했다.')
    cr=conditions(E)
    for i,title in enumerate(['1단계 조건 후보 비교','2단계 조건 후보 비교']):
        heading(d,title,2); table(d,['순위','ASKCOS: reagent / solvent / catalyst; T; score','Parrot: catalyst / solvent / reagent; score'],[(n,a,p) for n,a,p in cr[i]],[.45,3.7,3.2])
        if i==0: para(d,'1단계에서 ASKCOS는 ether·methanol·chloride 계열 조건을, Parrot은 isopropanol·methanol·water 계열 조건을 제안했다. Exact match보다 amine–epoxide 개환에 필요한 극성 환경과 염·염기 기능이 반복되는지가 중요한 비교 근거이다.')
        else: para(d,'2단계에서는 ASKCOS와 Parrot 모두 NaOH 또는 KOH와 ethanol·water 계열을 반복적으로 제안했다. 이는 1-naphthol의 phenoxide 형성과 친핵성 치환을 돕는 기능적 일치로 해석할 수 있으며, 실제 적용 전 용해도·상분리·고체 투입과 염기 안정성을 확인해야 한다.')
    heading(d,'7. EPI Suite 물성 및 물질별 취급 주의사항'); para(d,'EPI Suite는 경로를 자동 삭제하는 점수가 아니라 물질별 취급 주의사항을 제공하는 screening 도구이다. 일반적인 휘발성·녹는점·용해도 경고는 합성 불가능성을 의미하지 않는다.')
    ep=json.loads((E/'propranolol_epi_suite.json').read_text(encoding='utf-8'))['inputs']; table(d,['물질','BP (°C)','MP (°C)','VP (mmHg)','물질별 취급 주의사항'],[[x['name'],x['bp_c'],x['mp_c'],f"{x['vapor_pressure_mmhg']:.3g}", 'Ethylene oxide: 밀폐·환기·저온 주입' if x['name']=='ethylene oxide' else 'Isopropylamine: 휘발 손실·증기 노출' if x['name']=='isopropylamine' else 'Chlorohydrin: 수용성·상분리 확인' if x['name']=='chlorohydrin intermediate' else '1-Naphthol: 고체 투입·가열 용해' if x['name']=='1-naphthol' else 'Propranolol: 고체 투입·분진·용해·분리 확인'] for x in ep],[1.25,.7,.7,.8,2.85])
    heading(d,'8. rxn_yields 산출율 예측'); para(d,'rxn_yields는 표준화 reaction SMILES를 입력으로 받아 단계별 조건에서의 수율을 예측하고, 연속 경로에서는 단계별 예측값의 geometric mean을 계산한다. 예측값은 실제 실험 수율이 아니라 학습 데이터 분포에 기반한 screening 근거이므로 조건과 기질 차이에 따른 불확실성을 함께 고려해야 한다.')
    table(d,['단계','예측 수율'],[['1','20.38%'],['2','58.64%'],['경로 geometric mean','약 34.63%']],[1.0,6.0])
    heading(d,'9. DRFP fingerprint 및 reference reaction similarity'); dr=json.loads((E/'propranolol_drfp_similarity.json').read_text(encoding='utf-8')); para(d,'DRFP active bit 수는 fingerprint에서 켜진 bit의 개수이며 Tanimoto similarity와 구분된다. reference set은 중복 제거 후 고정 seed로 추출한 USPTO yield 데이터 5,000개 반응이다.')
    for i,x in enumerate(dr,1):
        rows=[(j,f"{z['similarity']:.4f}",f"{z['yield']:.1f}%") for j,z in enumerate(x['top10'][:5],1)]; rows.append(('top-5 평균',f"{x['top5_mean_similarity']:.4f}",'—')); heading(d,f'{i}단계 top-5 reference 결과',2); table(d,['순위','Tanimoto similarity','reference yield'],rows,[1.2,2.0,1.7])
    para(d,'1단계 top-1은 0.1818, top-5 평균은 0.1432이고 2단계 top-1은 0.2353, top-5 평균은 0.1781이다. 2단계가 reference reaction space에 상대적으로 더 가까운 fingerprint를 보였다는 뜻이며, 수율을 직접 보장하는 값은 아니다. 두 단계 모두 Tanimoto similarity가 전반적으로 낮은 편이므로 reference reaction space와의 구조적 유사성이 제한적이라는 점에 주의해야 한다.')
    heading(d,'10. MOPAC 전자구조 분석'); table(d,['항목','정의','결과'],[['Heat of formation','분자 생성 엔탈피','-48.06705 kcal/mol'],['HOMO / LUMO','최고 점유·최저 비점유 분자궤도','-8.391 / -0.315 eV'],['HOMO-LUMO gap','두 궤도 에너지 차이','8.076 eV'],['Dipole moment','전하 분포의 방향성과 크기','1.348 D'],['Gradient norm','구조 최적화 에너지 기울기 크기','0.6073'],['상태','SCF·종료·정지점 확인','SCF field achieved; Job ended normally; Heat of formation stationary']],[1.35,3.45,2.2])
    para(d,'PM7은 전자 슈뢰딩거 방정식을 그대로 풀기에는 계산량이 큰 부분을 경험적으로 매개변수화한 반경험적 양자화학 방법이다. 즉 원자 궤도와 전자 상호작용을 완전히 처음부터 계산하는 대신, 실험·고급 계산으로 보정된 매개변수를 사용해 분자의 전자에너지와 최적 구조를 비교적 낮은 비용으로 추정한다. SCF field achieved는 전자 밀도와 분자궤도를 한 번 계산하고 끝내는 것이 아니라, 계산된 전자 밀도로 궤도를 다시 갱신하는 반복을 수행한 뒤 이전 단계와 현재 단계의 전자 상태가 자기일관적으로 맞을 때까지 수렴했다는 뜻이다. Job ended normally은 계산이 오류나 시간 제한으로 중단되지 않고 정상 종료되었다는 의미이며, Heat of formation stationary는 구조를 움직이며 생성 엔탈피를 낮추는 과정에서 에너지 변화와 기울기가 정지점에 도달했다는 뜻이다. 따라서 먼저 정상 종료·SCF 수렴·정지점 확인을 통해 계산 구조가 수치적으로 해석 가능한지 판단하고, heat of formation과 gradient norm으로 최적화된 구조의 내부 일관성을 확인한 뒤, HOMO·LUMO와 그 차이로 전자 에너지 준위의 맥락을, dipole moment로 전하 분리와 극성을 해석한다. 이 값들은 전자구조와 계산 구조의 보조 근거일 뿐이며 용매, 혼합, 물질전달, 선택성, workup, 실제 반응속도와 실험 수율을 포함하지 않으므로 수율로 직접 변환할 수 없다.')
    heading(d,'11. Hard gate 적용'); para(d,'Hard gate는 치명적인 결격 사항만 제거한다. SMILES 파싱 실패, 반응 전후가 변하지 않는 no-op, MOPAC SCF 실패처럼 후속 분석이 불가능한 경우가 대상이다. EPI Suite의 일반적인 휘발성·녹는점·용해도 경고는 hard gate가 아니라 물질별 취급 주의사항으로 남겼다.')
    heading(d,'12. 연구 의의 및 최종 분석 결론'); para(d,'본 분석은 실제 합성에 들어가기 전에 경로의 반응 연결성, 조건 후보, 단계별 수율, reference reaction과의 적용범위, 전자구조 계산 상태 및 물질별 취급 요소를 한 번에 점검할 수 있다는 의의가 있다. 따라서 실험 전에 예상되는 취급 부담과 조건 검증 항목을 미리 확인하고, 후속 실험에서 우선적으로 검토할 변수와 실패 가능성을 줄이는 데 활용할 수 있다.')
    table(d,['검토 항목','최종 분석 요약'],[['합성 경로','Isopropylamine + Ethylene oxide → Chlorohydrin candidate; 이후 1-Naphthol과 결합해 Target ether product 형성'],['합성 조건','1단계는 극성 용매·amine–epoxide 개환 기능, 2단계는 NaOH/KOH와 ethanol·water 계열의 phenoxide 형성 기능을 중심으로 비교'],['산출율','1단계 20.38%, 2단계 58.64%, 경로 geometric mean 약 34.63%'],['DRFP','1단계 top-1/top-5 평균 0.1818/0.1432, 2단계 0.2353/0.1781; reference set 5,000개'],['MOPAC','PM7 계산 정상 종료; HOMO–LUMO gap 8.076 eV; 수율 변환값이 아닌 전자구조 보조 근거'],['EPI Suite','Ethylene oxide 밀폐·환기·저온 주입, Isopropylamine 증기 노출, Chlorohydrin 상분리, 고체 물질의 투입·용해·분리 확인']], [0.95,6.35])
    para(d,'최종적으로 우선 검토할 경로는 Figure 2의 2단계 경로이다. 이 결론은 단일 지표의 수치만으로 결정한 것이 아니라, 반응 구조의 연결성, 조건 모델의 기능적 일치, 수율 screening, DRFP 적용범위, MOPAC 정상 계산 및 EPI Suite 취급 주의사항을 함께 검토한 결과이다. EPI Suite의 주의사항은 합성 불가능성을 뜻하지 않으며, 실제 합성 전에는 밀폐·환기, 저온 주입, 용해도·상분리 및 고체 취급 조건을 별도로 확인해야 한다.')
    heading(d,'13. 사용 도구와 재현성 요약'); para(d,'모든 결과는 GitHub 저장소의 experiment 폴더에 저장된 기존 출력 파일을 읽어 정리했다. 아래 표는 각 도구의 목적, 입력·출력 형식, 확인된 성능 또는 실행 과정의 제한사항을 요약한 것이다.')
    table(d,['도구·모델','사용 목적','입력 형식','출력 형식','성능·실행 과정의 비고'],[
        ['AiZynthFinder','retrosynthesis 합성 경로 생성','표적 SMILES','product>>precursors 경로, 정책 확률, 재고 상태','14개 후보 중 검토 경로 선정; 이후 reactants>>product로 표준화'],
        ['SynthEx','추가 경로 탐색','표적 구조·생성형 모델 자격 증명','추가 합성 경로','Gemini API 자격 증명과 실행 자산을 사용할 수 없어 미실행'],
        ['ASKCOS','단일 경로의 합성 조건 제안','단계별 reaction SMILES','reagent·solvent·catalyst·temperature·score 후보','단계별 top-k 출력; score는 Parrot과 직접 합산하지 않음'],
        ['Parrot','단일 경로의 합성 조건 제안','단계별 reaction SMILES','top-k 조건과 ranking score CSV','조건 역할은 비교 가능하지만 score 체계가 달라 raw score 비교 불가'],
        ['rxn_yields','단계 및 경로 산출율 계산','표준화 reaction SMILES','단계별 예측 수율(%)·geometric mean','20.38%, 58.64%, 약 34.63%; 실험 수율이 아닌 screening 예측'],
        ['DRFP','reference reaction과의 적용범위 평가','reactants>>product 반응식','active bit·top-k Tanimoto·reference yield','5,000개 reference set; similarity가 낮아 해석에 주의'],
        ['EPI Suite','물성 및 물질별 취급 주의사항','물질별 SMILES','BP·MP·VP·용해도 등 물성값','경로 삭제 점수가 아니며 일반적인 취급 경고로 해석'],
        ['MOPAC PM7','전자구조·구조 안정성 보조 분석','분자 구조 및 PM7 계산 입력','Heat of formation·HOMO/LUMO·gap·dipole·SCF 상태','SCF field achieved·Job ended normally 확인; 수율로 변환하지 않음']],
        [.9,1.25,1.25,1.55,2.35])
    para(d,'저장소 경로: https://github.com/lsyoon613/organic-synthesis-report. 분석은 새로운 실험이나 모델 실행을 수행하지 않고 기존 experiment 결과만 사용했으며, SynthEx 미실행과 낮은 DRFP similarity는 최종 해석의 제한사항으로 기록했다.')
    d.save(OUT)
if __name__=='__main__': main()
