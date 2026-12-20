# Valsartan experiment

이 폴더는 `C:\Users\DS\Desktop\valsartan-aizynth-result.zip`에서 가져온 AiZynthFinder 결과를 기준으로 구성했다.

## 실행 상태

- AiZynthFinder: 완료. 원본 요약 기준 `is_solved=true`, route 771개, solved route 2개, 3단계, stock precursor 4개.
- ASKCOS: 실행 불가. 사용자가 실행 결과를 넣을 수 있도록 `valsartan_askcos_standardized.json` 템플릿을 둔다.
- Parrot: 미실행. `valsartan_parrot_conditions.csv` 템플릿을 둔다.
- rxn_yields: 위 조건 입력 후 실행.
- DRFP: reference set과 similarity 결과 입력 후 실행.
- EPI Suite: 단계별 물질을 사용자가 직접 계산하여 `valsartan_epi_suite.json`에 입력.
- MOPAC: 단계별 반응물 계산 후 `.out/.arc/.mop`를 넣고 요약을 작성.
- Discovery Studio: 사용자가 생성한 단계별 캡처를 `visualization/`에 저장하면 스킬이 삽입.

누락된 결과는 보고서에서 `미실행/사용자 입력 대기`로 표시하며 임의의 수치를 만들지 않는다.
