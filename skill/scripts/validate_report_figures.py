"""Fail fast when a stored report figure is missing or visually blank."""
from pathlib import Path
from PIL import Image, ImageChops

ROOT=Path(__file__).parents[2]
for name in ('figure_1_workflow.png','figure_2_detailed_reactions.png','figure_3_supplier_route.png'):
    path=ROOT/'report'/'figure'/name
    if not path.exists(): raise SystemExit(f'MISSING FIGURE: {path}')
    im=Image.open(path).convert('RGB')
    diff=ImageChops.difference(im,Image.new('RGB',im.size,'white'))
    if diff.getbbox() is None: raise SystemExit(f'BLANK FIGURE: {path}')
    pixels=list(im.getdata()); nonwhite=sum(p!=(255,255,255) for p in pixels)/len(pixels)
    if nonwhite < 0.005: raise SystemExit(f'SUSPICIOUSLY BLANK FIGURE: {path} ({nonwhite:.4%})')
    print(f'OK {name}: {im.size}, non-white={nonwhite:.2%}')
