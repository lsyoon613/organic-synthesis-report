from pathlib import Path
from PIL import Image,ImageDraw,ImageFont

root=Path(r'C:\Users\DS\figure_prototype\valsartan_screens'); out=Path(r'C:\Users\DS\figure_prototype')
imgs={k:Image.open(root/f'capture_{v}.png').convert('RGB') for k,v in {'final':1,'boronic':2,'bromoamine':3,'acylchloride':4,'bromovaline':5,'ketoacid':6,'acylintermediate':7}.items()}
W,H=1800,1500; canvas=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(canvas); blue=(31,78,121); yellow=(190,170,0); red=(210,40,40)
font=ImageFont.truetype('C:/Windows/Fonts/malgun.ttf',30) if Path('C:/Windows/Fonts/malgun.ttf').exists() else None
small=ImageFont.truetype('C:/Windows/Fonts/malgun.ttf',22) if Path('C:/Windows/Fonts/malgun.ttf').exists() else None
rows=[('1단계: α-ketoisovaleric acid + 4-bromobenzylamine → bromobenzyl valine', [('ketoacid','α-ketoisovaleric acid\n친전자성 케톤 C\n가림: 중간'),('bromoamine','4-bromobenzylamine\n친핵성 N\n가림: 낮음'),('bromovaline','브로모벤질 발린 중간체\n생성물')]),('2단계: pentanoyl chloride + bromobenzyl valine → N-pentanoyl intermediate', [('acylchloride','pentanoyl chloride\n친전자성 carbonyl C\nCl 이탈기\n가림: 낮음'),('bromovaline','브로모벤질 발린 중간체\n친핵성 N\n가림: 중간'),('acylintermediate','N-pentanoyl 브로모 중간체\n생성물')]),('3단계: tetrazole phenyl boronic acid + N-pentanoyl intermediate → valsartan', [('boronic','테트라졸-페닐보론산\n결합 탄소–B\n가림: 높음'),('acylintermediate','N-pentanoyl 브로모 중간체\n결합 탄소–Br\n가림: 중간'),('final','발사르탄 최종 생성물')])]
for ri,(title,items) in enumerate(rows):
 y=ri*490; d.rectangle((30,y+15,W-30,y+465),outline=(215,229,242),width=3); d.text((55,y+35),title,fill=blue,font=font)
 xs=[70,610,1240]
 for j,(key,label) in enumerate(items):
  im=imgs[key].copy(); im.thumbnail((420,300)); x=xs[j]+(420-im.width)//2; canvas.paste(im,(x,y+105)); d.text((xs[j]+210,y+420),label,fill=blue,font=small,anchor='ma',align='center'); d.line((xs[j]+210,y+410,x+im.width//2,y+300),fill=red,width=3); d.polygon([(x+im.width//2,y+300),(x+im.width//2-8,y+318),(x+im.width//2+8,y+318)],fill=red)
  if j<2: d.line((xs[j]+445,y+260,xs[j+1]-20,y+260),fill=blue,width=4); d.polygon([(xs[j+1]-20,y+260),(xs[j+1]-42,y+248),(xs[j+1]-42,y+272)],fill=blue)
canvas.save(out/'valsartan_3d_route_composite.png')
(out/'valsartan_3d_accessibility_analysis.txt').write_text('반응 중심 및 입체 가림 분석\n\n1단계: α-ketoisovaleric acid의 케톤 탄소는 입체적으로 중간 정도 가림이다. 인접 이소프로필과 카복실기가 접근 경로를 제한하므로 아민 접근 방향을 하나로 고정해 비교할 필요가 있다. 4-bromobenzylamine의 질소는 말단에 있어 낮은 가림으로 보이며, 벤질 탄소와 브로모 치환기는 반대쪽에 있어 N 접근성이 상대적으로 좋다.\n\n2단계: pentanoyl chloride의 carbonyl C는 Cl과 O가 노출되어 낮은 가림이다. 브로모벤질 발린 중간체의 아민 N은 벤질기·발린 골격에 의해 중간 정도 가림이 있으므로 염기와 용매에 따른 자세 변화가 중요하다.\n\n3단계: Suzuki coupling에서 단순 친핵체/친전자체 대신 C–B와 C–Br 결합 탄소를 본다. 보론산의 결합 탄소는 B(OH)2와 테트라졸/페닐 골격 사이에 있어 캡처상 높은 가림으로 보인다. 브로모 중간체의 C–Br 탄소는 벤질 고리 가장자리에 있어 중간 가림이며, N-pentanoyl 및 발린 골격이 접근 방향을 제한한다.\n\n주의: 이는 제공된 space-filling 캡처에 대한 정성적 접근성 평가이며, 전이상태·반응좌표·정량적 입체장애 에너지 계산이 아니다.\n',encoding='utf8')
