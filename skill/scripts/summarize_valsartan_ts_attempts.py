import json,re
from pathlib import Path
e=Path(__file__).parents[2]/'experiment'/'valsartan'/'mopac_ts_irc'; rows=[]
for f in sorted(e.glob('*.out')):
 t=f.read_text(errors='ignore'); hf=re.search(r'FINAL HEAT OF FORMATION =\s*([\-0-9.]+)',t); g=re.search(r'GRADIENT NORM\s*=\s*([\-0-9.]+)',t); rows.append({'file':f.name,'job_ended_normally':'JOB ENDED NORMALLY' in t,'scf_achieved':'SCF FIELD WAS ACHIEVED' in t,'heat_of_formation_kcal_mol':float(hf.group(1)) if hf else None,'gradient_norm':float(g.group(1)) if g else None,'valid_ts':bool(hf and g and float(g.group(1))<1.0 and 'SADDLE' in t),'note':'TS keyword attempt only; valid saddle point requires convergence and a verified single negative mode.'})
(e/'ts_attempt_summary.json').write_text(json.dumps({'status':'attempted','irc_status':'not run because no verified TS was obtained','results':rows},ensure_ascii=False,indent=2),encoding='utf8')
