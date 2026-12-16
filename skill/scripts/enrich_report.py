import csv, json, zipfile, tempfile, shutil
from pathlib import Path
from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT=Path(__file__).parents[2]; EXP=ROOT/'experiment'; REPORT=ROOT/'report'/'propranolol_synthesis_report.docx'; BLUE='1F4E79'
def shade(cell, fill=BLUE):
    tcPr=cell._tc.get_or_add_tcPr(); sh=OxmlElement('w:shd'); sh.set(qn('w:fill'),fill); tcPr.append(sh)
def table(doc, headers, rows, widths=None):
    t=doc.add_table(rows=1, cols=len(headers)); t.style='Table Grid'; t.alignment=WD_TABLE_ALIGNMENT.CENTER
    for i,h in enumerate(headers):
        c=t.rows[0].cells[i]; c.text=h; shade(c)
        for r in c.paragraphs[0].runs: r.bold=True; r.font.color.rgb=RGBColor(255,255,255); r.font.size=Pt(8)
    for row in rows:
        cells=t.add_row().cells
        for i,v in enumerate(row):
            cells[i].text=str(v)
            for p in cells[i].paragraphs:
                p.paragraph_format.space_after=Pt(0)
                for r in p.runs: r.font.size=Pt(7.5)
            if i==0:
                for r in cells[i].paragraphs[0].runs: r.bold=True
    return t
def p(doc,text,bold_prefix=None):
    q=doc.add_paragraph(); q.paragraph_format.space_after=Pt(3)
    if bold_prefix and text.startswith(bold_prefix):
        q.add_run(bold_prefix).bold=True; q.add_run(text[len(bold_prefix):])
    else: q.add_run(text)
    return q
def ask_rows(data, idx):
    out=[]
    for i,x in enumerate(data[idx]['output'][:5],1):
        a={z['role']:z['smi_or_name'] for z in x['agents']}; out.append((i, f"reagent={a.get('REAGENT','-')}; solvent={a.get('SOLVENT','-')}; catalyst={a.get('CATALYST','-')}; T={x['temperature']:.1f} °C; score={x['score']:.4f}"))
    return out
def parrot_rows(rows, idx):
    out=[]; start=0 if idx==0 else 15
    for i,row in enumerate(rows[start:start+5],1):
        out.append((i, f"catalyst={row['catalyst1'] or '-'}; solvent={row['solvent1'] or '-'}{('/'+row['solvent2']) if row['solvent2'] else ''}; reagent={row['reagent1'] or '-'}{('/'+row['reagent2']) if row['reagent2'] else ''}; score={row['scores']}"))
    return out
def main():
    doc=Document(REPORT); ask=json.loads((EXP/'propranolol_askcos_standardized.json').read_text(encoding='utf8'))
    with open(EXP/'propranolol_parrot_standardized.csv',encoding='utf-8-sig',newline='') as f: par=list(csv.DictReader(f))
    dr=json.loads((EXP/'propranolol_drfp_similarity.json').read_text(encoding='utf8'))
    doc.add_heading('도구 출력 상세 비교 및 해석 보강',1)
    p(doc,'ASKCOS와 Parrot은 동일한 반응 입력을 사용하더라도 score의 정의와 조건 표현 방식이 다르므로 raw score를 합산하지 않았다. 아래 표는 각 단계의 상위 후보를 좌우로 나란히 배치한 것이며, 최종 해석은 촉매·염기·용매의 기능적 역할과 chemical family를 기준으로 수행했다.')
    for idx,title in enumerate(['1단계: Isopropylamine + Ethylene oxide → Chlorohydrin candidate','2단계: Chlorohydrin candidate + 1-Naphthol → Target ether product']):
        doc.add_heading(title,2); ar=ask_rows(ask,idx); pr=parrot_rows(par,idx)
        table(doc,['순위','ASKCOS 출력','Parrot 출력'],[(i,a,pr[i-1][1]) for i,a in ar])
        if idx==0: p(doc,'1단계에서 ASKCOS 상위 후보는 ether 계열 reagent와 methanol·무용매·chloride 계열 solvent를 섞어 제안했고, Parrot top-1은 isopropanol을 solvent로 제시했다. 두 모델의 exact match는 제한적이지만, amine–epoxide 개환에 필요한 극성 환경과 염기·염 형태가 반복된다는 기능적 공통점이 보인다. ASKCOS score와 Parrot score는 서로 다른 학습·정규화 체계의 값이므로 합산하지 않고 후보군의 역할과 chemical family만 비교했다.')
        else: p(doc,'2단계에서 ASKCOS는 NaOH·KOH와 같은 강염기성 환경 및 70–85 °C 부근의 조건을 상위에 배치했고, Parrot top-1과 top-2도 ethanol과 sodium·potassium hydroxide 조합을 제안했다. 따라서 두 모델의 exact match보다 phenoxide 형성과 친핵성 치환을 돕는 강염기·알코올/수계 기능의 일치가 중요한 비교 근거가 된다. 최종 조건은 실제 용해도, 상분리, 고체 투입 및 열·염기 안정성 확인이 필요하다.')
    doc.add_heading('DRFP 개별 reference 비교',1)
    p(doc,'DRFP active bit 수는 각 반응 fingerprint에서 켜진 bit의 개수이며, 유사도 자체가 아니다. top-1과 top-5 평균은 5,000개 reference reaction과 계산한 Tanimoto similarity이다. 아래에는 top-5 similarity와 해당 reference reaction의 yield를 모두 표시한 뒤 평균을 계산했다.')
    for idx,d in enumerate(dr,1):
        rows=[]
        for rank,x in enumerate(d['top10'][:5],1): rows.append((rank,f"{x['similarity']:.4f}",f"{x['yield']:.1f}%"))
        rows.append(('평균',f"{d['top5_mean_similarity']:.4f}",'—'))
        doc.add_heading(f'{idx}단계 reference top-5',2); table(doc,['순위','Tanimoto similarity','reference yield'],rows)
    p(doc,'1단계의 top-1 similarity는 0.1818, top-5 평균은 0.1432이고 2단계는 각각 0.2353과 0.1781이다. 이는 2단계가 reference reaction space에서 상대적으로 더 가까운 fingerprint를 보였다는 뜻이지, 해당 단계의 실제 수율을 직접 예측하거나 보장한다는 뜻은 아니다.')
    doc.add_heading('MOPAC 항목 정의와 상태 해석',1)
    table(doc,['항목','정의','상태·값'],[
        ('Heat of formation','분자의 생성 엔탈피를 반경험적 계산으로 표현한 값','-48.06705 kcal/mol'),
        ('HOMO / LUMO','가장 높은 점유 분자궤도와 가장 낮은 비점유 분자궤도','-8.391 / -0.315 eV'),
        ('HOMO–LUMO gap','두 궤도 에너지 차이로 전자 여기·반응성 해석에 쓰이는 지표','8.076 eV'),
        ('Dipole moment','분자 전하 분포의 방향성과 크기를 나타내는 쌍극자 모멘트','1.348 D'),
        ('Gradient norm','구조 최적화에서 에너지 표면의 기울기 크기','0.6073'),
        ('계산 상태','SCF 수렴·계산 종료·정상점 여부를 확인하는 상태 정보','SCF field achieved; Job ended normally; Heat of formation stationary')])
    p(doc,'PM7은 분자 궤도와 구조를 계산하는 반경험적 Hamiltonian이다. SCF field achieved는 자기일관장(self-consistent field) 반복이 목표 상태에 도달했다는 뜻이고, Job ended normally은 계산이 오류로 중단되지 않고 정상 종료되었다는 뜻이다. Heat of formation stationary는 최적화 과정에서 생성 엔탈피가 정지점에 도달했음을 의미한다. 이 수치들은 전자구조와 구조 안정성의 보조 근거이며 수율로 직접 변환하지 않았다.')
    doc.add_heading('Hard gate와 단일 경로의 scoring 적용 범위',1)
    p(doc,'Hard gate는 후보 경로의 치명적인 결격 사항을 먼저 걸러내는 절차이다. SMILES 파싱 실패, 반응 전후 구조가 변하지 않는 no-op, MOPAC SCF 실패처럼 후속 해석 자체가 불가능한 경우를 제외 대상으로 둔다. 반면 EPI Suite의 휘발성·녹는점·용해도 경고는 경로 삭제 조건이 아니라 물질별 취급 주의사항으로 남긴다.')
    p(doc,'이번 experiment에는 비교할 독립적인 합성 경로가 하나만 남아 있으므로 수율 0.40, 조건 0.20 등의 임의 가중치를 이용한 경로 간 Pareto 순위는 계산하지 않았다. 여러 경로가 있을 때에는 수율·조건·DRFP 적용범위·MOPAC 일관성·취급성의 각 항목을 0–1로 정규화한 뒤 가중합을 계산하고, hard gate 통과 여부와 함께 비지배해를 비교할 수 있다. 현재 결과의 의미는 한 경로를 여러 도구로 교차 검토했다는 데 있으며, 임의의 종합점수로 경로 우열을 확정한 것은 아니다.')
    doc.add_heading('최종 경로 시각화와 검토 결론',1)
    p(doc,'최종 검토 경로는 Figure 2에 표시한 두 단계이다. 1단계에서는 Isopropylamine과 Ethylene oxide로 Chlorohydrin candidate를 만들고, 2단계에서는 이를 1-Naphthol과 반응시켜 Target ether product를 형성한다. 단계별 rxn_yields 예측값은 20.38%와 58.64%이며 경로 geometric mean은 약 34.63%이다. 2단계의 DRFP top-1과 top-5 평균은 각각 0.2353과 0.1781이다. 이 경로는 MOPAC이 정상 종료된 전자구조 보조 근거와 함께 검토되었지만, EPI Suite 주의사항은 합성 불가능성을 의미하지 않는다.')
    doc.save(REPORT)
if __name__=='__main__': main()
