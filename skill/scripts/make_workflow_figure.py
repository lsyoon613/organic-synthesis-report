from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
R=Path(__file__).parents[2]/'report'/'figure'
W,H=1981,721
im=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(im)
font='C:/Windows/Fonts/malgun.ttf'; bold='C:/Windows/Fonts/malgunbd.ttf'
def F(size, b=False): return ImageFont.truetype(bold if b else font,size)
navy='#1F4E79'; fill='#EAF2F9'
top=[('입력','SMILES'),('AiZynthFinder','합성 경로 생성'),('표준화','역합성 → 순방향'),('ASKCOS·Parrot','합성 조건 제안'),('rxn yields','수율 예측')]
bot=[('DRFP','reference 유사도'),('EPI Suite','물성·취급'),('MOPAC','전자구조'),('3D 입체구조','접근성 시각화')]
def box(x,y,w,h,a,b):
 d.rounded_rectangle((x,y,x+w,y+h),radius=5,fill=fill,outline=navy,width=5)
 d.text((x+w/2,y+37),a,font=F(25,True),fill=navy,anchor='ma')
 d.text((x+w/2,y+89),b,font=F(20),fill='#4D6B8D',anchor='ma')
def arrow(x1,y1,x2,y2):
 d.line((x1,y1,x2,y2),fill=navy,width=5)
 d.polygon([(x2,y2),(x2-20,y2-12),(x2-20,y2+12)],fill=navy)
xs=[56,391,726,1061,1396]; y=163; w=313; h=139
for i,(a,b) in enumerate(top):
 box(xs[i],y,w,h,a,b)
 if i<4: arrow(xs[i]+w+3,y+h//2,xs[i+1]-8,y+h//2)
bx=[307,642,977,1312]; by=407
for i,(a,b) in enumerate(bot):
 box(bx[i],by,w,h,a,b)
 if i<3: arrow(bx[i]+w+3,by+h//2,bx[i+1]-8,by+h//2)
arrow(xs[-1]+w//2, y+h+3, bx[0]+w//2, by-8)
d.text((W//2,650),'Figure 1. 유기합성 경로 분석 및 3D 입체구조 시각화 workflow',font=F(31,True),fill=navy,anchor='ma')
im.save(R/'figure_1_workflow.png')
