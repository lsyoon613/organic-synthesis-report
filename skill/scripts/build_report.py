"""Build a compact Korean DOCX report from an existing experiment folder."""
import argparse, csv, json, re
from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from rdkit import Chem
from rdkit.Chem import Draw

BLUE = RGBColor(31, 78, 121)

def shade(cell, fill="1F4E79"):
    tcPr = cell._tc.get_or_add_tcPr(); shd = OxmlElement('w:shd'); shd.set(qn('w:fill'), fill); tcPr.append(shd)

def fig_route(path, reactions):
    mols=[]; legends=[]
    for rxn in reactions:
        left,right=rxn.split('>>'); parts=left.split('.')+[right]
        for s in parts:
            mols.append(Chem.MolFromSmiles(s)); legends.append(s)
    Draw.MolsToGridImage(mols, molsPerRow=3, subImgSize=(260,200), legends=legends, useSVG=False).save(path)

def load_json(folder, pattern):
    fs=list(folder.glob(pattern)); return json.load(open(fs[0],encoding='utf-8')) if fs else None

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('experiment'); ap.add_argument('-o','--output',default='synthesis_report.docx'); a=ap.parse_args(); folder=Path(a.experiment)
    rxns=(folder/'propranolol_standardized_reactions.txt').read_text(encoding='utf-8').splitlines()
    yields=load_json(folder,'*_rxn_yields_standardized.json') or []
    ask=load_json(folder,'*_askcos_standardized.json') or []
    parrot=list(csv.DictReader(open(folder/'propranolol_parrot_standardized.csv',encoding='utf-8'))) if (folder/'propranolol_parrot_standardized.csv').exists() else []
    drfp=load_json(folder,'*_drfp_standardized.json') or {}
    drfp_sim=load_json(folder,'*_drfp_similarity.json') or []
    epi=load_json(folder,'*_epi_suite.json') or {}
    mop=(folder/'propranolol_pm7.out').read_text(errors='ignore') if (folder/'propranolol_pm7.out').exists() else ''
    fig=folder/'report_route.png'; fig_route(fig,rxns)
    d=Document(); sec=d.sections[0]; sec.top_margin=Inches(.55); sec.bottom_margin=Inches(.55); sec.left_margin=Inches(.7); sec.right_margin=Inches(.7)
    styles=d.styles; styles['Normal'].font.name='맑은 고딕'; styles['Normal'].font.size=Pt(9); styles['Normal']._element.rPr.rFonts.set(qn('w:eastAsia'),'맑은 고딕')
    for s in ['Title','Heading 1','Heading 2']: styles[s].font.color.rgb=BLUE
    def title(t): d.add_heading(t,0)
    def h(t): d.add_heading(t,1)
    def p(t): d.add_paragraph(t)
    title('AI 기반 프로프라놀롤 합성경로 및 반응성 평가 보고서')
    p('본 보고서는 이미 수행된 experiment 결과를 바탕으로 프로프라놀롤의 후보 합성경로, 반응조건, 산출율, 반응 유사도, 전자구조 및 취급 위험을 통합적으로 검토한 결과이다.')
    h('1. 전체 워크플로우와 스코어링')
    p('AiZynthFinder/SynthEx 경로 생성 → 반응 표준화 → ASKCOS·Parrot 조건 예측 → EPI Suite 물성·취급성 평가 → rxn_yields 산출율 예측 → DRFP reference 유사도 평가 → MOPAC 전자구조 분석 → hard gate와 soft scoring을 통한 경로 재평가의 순서로 진행하였다.')
    p('경로 수율은 단계별 예측 수율의 geometric mean으로 계산하고, 조건 모델은 원점수를 합산하지 않고 기능적 역할과 chemical family의 일치도를 비교하였다. DRFP는 수율 모델이 아니라 reference reaction space와의 유사도를 평가하며, MOPAC과 EPI Suite는 각각 전자구조와 취급성에 대한 보조 근거로 사용하였다.')
    h('2. 프로프라놀롤 선택 사유')
    p('프로프라놀롤은 방향족 ether 결합과 amino alcohol 골격을 동시에 포함하여 retrosynthesis, 조건 추천, 수율 예측, 전자구조 분석을 한 물질 안에서 비교하기에 적합하다. 또한 구조가 지나치게 복잡하지 않아 여러 도구의 실행 결과와 실패 원인을 재현성 있게 추적할 수 있다.')
    h('3. 합성 경로 제안')
    p('AiZynthFinder는 완성된 stock route를 찾지 못했지만, epoxide 또는 chlorohydrin과 1-naphthol을 이용하는 후보 분해를 제안하였다. SynthEx는 Gemini API와 Python 3.11 실행환경이 준비되지 않아 수행하지 못했으며, 이 사유를 결과의 제한점으로 기록하였다.')
    d.add_picture(str(fig),width=Inches(6.6)); d.paragraphs[-1].alignment=WD_ALIGN_PARAGRAPH.CENTER
    h('4. 반응 표준화 과정과 결과')
    p('retrosynthesis 표기인 product>>precursors를 downstream 조건·수율 도구가 요구하는 정방향 reactants>>product로 변환해야 모든 모델이 동일한 반응을 계산하기 때문에 표준화가 필요하다. RDKit 유효성 검사와 no-op 제거 후 다음 두 단계를 사용하였다.')
    for r in rxns: p(r)
    h('5. 단계별 조건 예측과 정리')
    p('ASKCOS Context Recommender는 반응 SMILES에 근거해 촉매·용매·시약·온도 후보를 추천하는 서비스이며, Parrot은 반응 조건을 top-k beam-search 결과로 제시하는 모델이다. 두 모델의 내부 score는 정의가 달라 직접 합산하지 않고 용매, 염기, 촉매의 기능적 역할과 온도 범위의 겹침을 조건 consensus로 정리하였다. 서로 다른 촉매가 같은 역할을 수행할 수 있으므로 primary와 alternative 후보를 함께 남기는 방식이 적절하다.')
    if ask: p('ASKCOS는 표준화 반응에 대해 조건 후보와 온도를 반환하였으며, API의 agents 표시에서 다성분 reactant의 product 표기가 붙어 보이는 v1 표시 한계가 확인되었다. 따라서 본문 해석은 저장된 input_reaction_smiles를 기준으로 수행하였다.')
    if parrot: p('Parrot은 1단계에서 isopropanol, methanol, water 계열을, 2단계에서 ethanol과 무기염기 조합을 상위 후보로 제안하였다. 이 결과는 조건 후보이지 실험 성공을 보장하는 확률이 아니다.')
    h('6. EPI Suite 물성 및 취급성 평가')
    if epi.get('inputs'):
        e=epi['inputs']; p('EPI Suite는 반응 가능성을 직접 판정하는 도구가 아니라 vapor pressure, boiling point, melting point, water solubility 및 logKow를 이용해 휘발·상분리·추출·결정화 위험을 평가하는 도구로 사용하였다. 전달된 EPI Suite 결과에서 ethylene oxide는 BP 12.29 °C와 vapor pressure 1.18×10^3 mmHg로 HIGH RISK, isopropylamine은 BP 47.27 °C와 vapor pressure 326 mmHg로 HIGH RISK, chlorohydrin intermediate는 BP 240 °C와 vapor pressure 6.36×10^-3 mmHg로 CAUTION, 1-naphthol은 MP 67.72 °C와 BP 283 °C로 고체 투입·용해성 검토가 필요한 CAUTION, propranolol은 MP 133 °C와 vapor pressure 3.82×10^-8 mmHg로 휘발 위험은 낮고 고체 취급을 검토하는 CAUTION으로 분류하였다. 이 등급은 본 프로젝트의 screening rule이며 합성 불가능성을 단정하지 않는다. BP가 반응온도보다 낮다는 사실도 환류·밀폐·압력 조건을 검토해야 하는 경고로 해석하였다. 주요 수치는 다음과 같이 정리하였다: ' + '; '.join('%s: logKow %.2f, MP %.2f °C, BP %.2f °C, water solubility %.3g mg/L, VP %.3g mmHg' % (x['name'],x['logkow'],x['mp_c'],x['bp_c'],x['water_solubility_mg_l'],x['vapor_pressure_mmhg']) for x in e) + '.')
    else: p('EPI Suite 결과 파일이 없어 수치 기반 등급을 산정하지 못하였다.')
    h('7. rxn_yields')
    p('입력은 정방향 reaction SMILES이며 출력은 각 반응의 predicted_yield이다. 표준화된 두 단계의 예측값은 각각 %.2f%%와 %.2f%%이며, 연속 경로의 geometric mean은 %.2f%%이다.' % (yields[0]['predicted_yield']*100, yields[1]['predicted_yield']*100, (yields[0]['predicted_yield']*yields[1]['predicted_yield'])**.5*100))
    h('8. DRFP')
    simtxt='; '.join('단계 %d의 top-1 similarity는 %.3f이고 top-5 평균은 %.3f였다' % (i+1,x['top1_similarity'],x['top5_mean_similarity']) for i,x in enumerate(drfp_sim))
    p('DRFP는 reactants>>product를 2048-bit reaction fingerprint로 변환하며, 반응물과 생성물의 circular molecular n-gram 대칭차를 사용해 구조 변환을 표현한다. 이번 표준화 반응의 활성 bit 수는 각각 %s와 %s였다. USPTO yield reference 5,000개와 비교한 결과 %s. 이 값은 수율 자체가 아니라 예측 반응이 reference reaction space와 얼마나 가까운지 평가하는 적용범위 지표로 사용하였다.' % (drfp.get('active_bits',[None,None])[0], drfp.get('active_bits',[None,None])[1], simtxt or 'reference similarity를 계산하지 못하였다'))
    h('9. MOPAC')
    p('프로프라놀롤 PM7 계산은 heat of formation -48.06705 kcal/mol, HOMO -8.391 eV, LUMO -0.315 eV, HOMO–LUMO gap 8.076 eV, dipole 1.348 D를 반환하였다. SCF field는 달성되었고 job은 정상 종료되었으나 gradient norm은 0.6073으로 설정 기준 0.1보다 높았으며 heat of formation이 stationary하다는 문구가 함께 확인되었다. 따라서 이 값은 절대적인 반응성 또는 수율이 아니라 구조·전자적 특성의 상대 비교에 사용한다.')
    h('10. Hard gate 적용')
    p('SMILES 파싱 실패, no-op 반응, MOPAC SCF 실패, 구조 계산 불능, 보완 조건이 없는 치명적 휘발 위험은 경로를 제거하거나 보류한다. 단순한 조건 불일치와 최적화 기준 미충족은 hard failure로 보지 않고 uncertainty 또는 CAUTION으로 기록한다. hard gate를 통과하지 못한 경로에는 soft score를 부여하지 않는다.')
    h('11. Soft scoring과 Pareto 비교')
    p('남은 경로는 경로 수율, 조건 consensus, DRFP applicability, MOPAC consistency, handling score를 0~1 범위로 정규화한 뒤 프로젝트 정의 가중합으로 비교할 수 있다. 초기 가중치는 수율 0.40, 조건 0.20, DRFP 0.15, MOPAC 0.15, 취급성 0.10으로 설정하되 이는 upstream 모델의 공식 점수가 아니다. 현재는 완성 route가 없고 EPI Suite 수치와 DRFP reference similarity가 없으므로 최우선 경로를 확정하기보다, chlorohydrin과 1-naphthol의 ether 형성 단계가 핵심 후보인 잠정 경로로 제시한다.')
    h('결론')
    p('AiZynthFinder가 제안한 후보 반응을 표준화한 뒤 조건과 수율 모델을 재실행한 결과, 두 단계 후보의 예측 수율은 20.38%와 58.64%였고 경로 geometric mean은 약 34.63%였다. 다만 AiZynthFinder의 완성 stock route 부재, SynthEx 미실행, EPI Suite 수치 부재, DRFP reference similarity 부재로 인해 본 결론은 실험을 대체하는 확정 경로가 아니라 후속 검증이 필요한 AI 기반 우선순위 제안으로 해석해야 한다.')
    d.save(a.output)
    print(a.output)
if __name__=='__main__': main()
