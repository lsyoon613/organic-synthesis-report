from pathlib import Path
import subprocess

root=Path(__file__).parents[2]; src=root/'experiment'/'valsartan'/'mopac_extended'; out=root/'experiment'/'valsartan'/'mopac_ts_irc'; out.mkdir(exist_ok=True)
mopac=Path(r'C:\Users\DS\mopac-23.2.6\mopac-23.2.6-win\bin\mopac.exe')
for gas in sorted(src.glob('*_gas.mop')):
 name=gas.stem.replace('_gas','')
 lines=gas.read_text().splitlines(); lines[0]='PM7 TS GNORM=0.1'; lines[1]=name+' transition-state attempt'; f=out/(name+'_ts.mop'); f.write_text('\n'.join(lines)+'\n',encoding='ascii'); subprocess.run([str(mopac),str(f)],cwd=out,check=False,capture_output=True)
 print(f.name)
