import json, re
from pathlib import Path
e=Path(__file__).parents[2]/'experiment'/'valsartan'/'mopac_solved_route'; out=[]
for f in sorted(e.glob('*.out')):
 t=f.read_text(errors='ignore'); h=re.search(r'FINAL HEAT OF FORMATION =\s*([\-0-9.]+)',t); g=re.search(r'GRADIENT NORM\s*=\s*([\-0-9.]+)',t); hl=re.search(r'HOMO LUMO ENERGIES \(EV\) =\s*([\-0-9.]+)\s+([\-0-9.]+)',t); d=re.search(r'HYBRID\s+[-0-9.]+\s+[-0-9.]+\s+[-0-9.]+\s+([0-9.]+)',t); out.append({'file':f.name,'status':'SCF FIELD WAS ACHIEVED' in t and 'JOB ENDED NORMALLY' in t,'heat_of_formation_kcal_mol':float(h.group(1)) if h else None,'gradient_norm':float(g.group(1)) if g else None,'homo_ev':float(hl.group(1)) if hl else None,'lumo_ev':float(hl.group(2)) if hl else None,'gap_ev':float(hl.group(2))-float(hl.group(1)) if hl else None,'dipole_hybrid_D':float(d.group(1)) if d else None})
(e/'valsartan_mopac_summary.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
print(json.dumps(out,ensure_ascii=False))
