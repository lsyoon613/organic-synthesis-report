import json,re
from pathlib import Path
ROOT=Path(__file__).parents[2]; D=ROOT/'experiment'/'mopac_additional'; out={}
for p in sorted(D.glob('*.out')):
 s=p.read_text(encoding='latin-1',errors='ignore')
 def one(pattern,default=None):
  m=re.search(pattern,s,re.I); return m.group(1).strip() if m else default
 h=one(r'FINAL HEAT OF FORMATION\s*=\s*([-+0-9.]+)\s+KCAL/MOL')
 hm=re.search(r'HOMO LUMO ENERGIES \(EV\)\s*=\s*([-+0-9.]+)\s+([-+0-9.]+)',s,re.I)
 dip=one(r'\n\s*SUM\s+[-+0-9.]+\s+[-+0-9.]+\s+[-+0-9.]+\s+([-+0-9.]+)')
 grad=one(r'GRADIENT NORM\s*=\s*[-+0-9.]+\s*=\s*([-+0-9.]+)\s+PER ATOM')
 charges={}
 block=s.split('NET ATOMIC CHARGES AND DIPOLE CONTRIBUTIONS',1)[1].split('ATOMIC ORBITAL ELECTRON POPULATIONS',1)[0] if 'NET ATOMIC CHARGES AND DIPOLE CONTRIBUTIONS' in s else ''
 for m in re.finditer(r'^\s*(\d+)\s+([A-Z][a-z]?)\s+([-+0-9.]+)',block,re.M): charges[m.group(1)]={'element':m.group(2),'charge':float(m.group(3))}
 out[p.stem]={'heat_of_formation_kcal_mol':float(h) if h else None,'homo_ev':float(hm.group(1)) if hm else None,'lumo_ev':float(hm.group(2)) if hm else None,'gap_ev':round(float(hm.group(2))-float(hm.group(1)),4) if hm else None,'dipole_debye':float(dip) if dip else None,'gradient_per_atom':float(grad) if grad else None,'scf_field_achieved':'SCF FIELD WAS ACHIEVED' in s,'job_ended_normally':'JOB ENDED NORMALLY' in s,'heat_of_formation_stationary':'HEAT OF FORMATION IS ESSENTIALLY STATIONARY' in s,'net_atomic_charges':charges}
(D/'mopac_additional_summary.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
print(D/'mopac_additional_summary.json')
