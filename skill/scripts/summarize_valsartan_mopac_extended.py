import re,json
from pathlib import Path
e=Path(__file__).parents[2]/'experiment'/'valsartan'/'mopac_extended'; out=[]
for f in sorted(e.glob('*.out')):
 t=f.read_text(errors='ignore'); hl=re.search(r'HOMO LUMO ENERGIES \(EV\) =\s*([\-0-9.]+)\s+([\-0-9.]+)',t); hf=re.search(r'FINAL HEAT OF FORMATION =\s*([\-0-9.]+)',t); dip=re.findall(r' HYBRID\s+[-0-9.]+\s+[-0-9.]+\s+[-0-9.]+\s+([0-9.]+)',t)
 charges=[]
 for line in t.splitlines():
  m=re.match(r'\s+(\d+)\s+([A-Z][a-z]?)\s+([-0-9.]+)\s+',line)
  if m: charges.append({'atom':int(m.group(1)),'element':m.group(2),'charge':float(m.group(3))})
 out.append({'file':f.name,'converged':'SCF FIELD WAS ACHIEVED' in t and 'JOB ENDED NORMALLY' in t,'heat_of_formation_kcal_mol':float(hf.group(1)) if hf else None,'homo_ev':float(hl.group(1)) if hl else None,'lumo_ev':float(hl.group(2)) if hl else None,'gap_ev':float(hl.group(2))-float(hl.group(1)) if hl else None,'dipole_hybrid_D':float(dip[-1]) if dip else None,'mulliken_charges':charges})
(e/'valsartan_mopac_extended_summary.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf8')
print('written',len(out))
