# Captures de la 0.35 (30/11/2026, 22 h) : largeur 3378 px pour 1960 px « affichés ».
# Masques = floutage (noms) ; repères = pastilles numérotées ; R = recadrage (x0, y0, x1, y1), coordonnées affichées.
from PIL import Image, ImageDraw, ImageFilter, ImageFont
U='/mnt/user-data/uploads/'
F=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/ofl/opensans/OpenSans[wdth,wght].ttf',40)
try: F.set_variation_by_name('Bold')
except Exception: pass
S={
 'b02_accueil_module':('8861c27c',[],[(1530,243),(1740,243),(500,357),(1150,378),(1300,494),(1576,494),(1749,494),(1409,536),(1544,536),(1736,536)],(262,180,1890,680)),
 'b10_commandes':('93ad8839',[(415,726,565,752),(415,783,568,810),(415,838,588,864),(415,896,548,922),(415,981,572,1007)],
   [(292,503),(292,625),(1760,700),(318,1060),(555,908),(425,955)],(262,176,1890,1110)),
 'b10b_bouton_rappel':('4f96cf9b',[(378,612,520,636),(378,668,535,690),(378,730,555,770),(378,805,580,834),(378,845,575,885)],[(528,702)],(370,600,790,910)),
 'b20_rappel':('deedbdbd',[(408,275,800,298),(640,321,880,341),(335,371,470,393)],[(662,313),(1000,380),(508,705)],(240,176,1885,760)),
 'b19_config_rappel':('e976da92',[],[(845,968),(1012,1040),(322,1427),(498,1494)],(262,760,1890,1560)),
 'c01_haut':('d1540cf9',[],[(1270,800),(745,918),(1050,1298)],(585,176,1355,1395)),
 'c02_produits':('f445693d',[],[(976,690),(1129,690),(1232,741),(906,1700)],(585,520,1355,1795)),
}
def circle(d,x,y,n,s):
    r=int(26*s); d.ellipse((x-r,y-r,x+r,y+r),fill=(232,100,26),outline='white',width=int(4*s))
    t=str(n); w=d.textlength(t,font=F); d.text((x-w/2,y-r*0.85),t,fill='white',font=F)
for nom,(f,masks,pts,R) in S.items():
    im=Image.open(U+f+'-image.png').convert('RGB'); s=im.size[0]/1960
    for (a,b,c,e) in masks:
        box=tuple(int(v*s) for v in (a,b,c,e)); reg=im.crop(box)
        small=reg.resize((max(1,reg.width//18),max(1,reg.height//18)),Image.BILINEAR).resize(reg.size,Image.NEAREST).filter(ImageFilter.GaussianBlur(6))
        im.paste(small,box)
    d=ImageDraw.Draw(im)
    for i,(x,y) in enumerate(pts,1): circle(d,int(x*s),int(y*s),i,s/1.7)
    im=im.crop(tuple(int(v*s) for v in R)); im.thumbnail((1800,1800)); im.save('img/%s.jpg'%nom,quality=85); print(nom,im.size)
