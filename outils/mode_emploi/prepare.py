from PIL import Image, ImageDraw, ImageFilter, ImageFont
U='/mnt/user-data/uploads/'
DW={3250:1974,2922:2072,2354:2318}
CROP={3250:(65,176,1908,1790),2922:(68,183,2004,1680),2354:(76,205,2241,1495)}
F=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/ofl/opensans/OpenSans[wdth,wght].ttf',40)
try: F.set_variation_by_name('Bold')
except Exception: pass
# nom: (fichier, masques, repères[(x,y)], recadrage vertical optionnel (y0,y1) en coord. affichées)
S={
 'b01_accueil_paheko':('743f2384',[(329,212,900,262)],[(415,560)],None),
 'b02_accueil_module':('8c9aea2a',[],[(1795,310),(2042,310),(1527,447),(1852,447),(2052,447),(1655,494),(1812,494),(2040,494)],(205,700)),
 'b03_periode_haut':('f94bfe6a',[],[(1010,791),(990,1030),(1800,1370)],None),
 'b04_periode_producteurs':('0592c474',[],[(800,392),(1935,394),(1300,1092),(1180,1158),(660,1305)],(183,1340)),
 'b06_produits':('682ff5e3',[],[(1125,268),(475,367),(475,421),(475,471),(1545,705),(1650,705),(1795,705),(290,1253)],None),
 'b07_produit':('5128b7fd',[],[(530,1028),(935,1097),(860,754),(480,1362),(565,1428)],(176,1560)),
 'b08_reprendre':('540b45fe',[],[(700,749)],(176,830)),
 'b09_import_tableur':('afe6bdb3',[],[(575,597),(705,752),(720,961)],(176,1040)),
 'b10_commandes':('9a83c0d0',[(420,722,602,892)],[(543,545),(410,668),(1790,690),(735,948)],(176,1030)),
 'b11_commande':('21cab5d0',[(528,292,742,328),(392,460,670,489),(905,1100,1830,1138)],[(640,1058),(895,1148),(470,1262)],(176,1330)),
 'b12_par_lieu':('5da2dd25',[(362,880,528,909),(362,970,494,999),(362,1744,507,1773)],[(870,757),(1660,810)],None),
 'b13_pdf_preparation':('7112283a',[(560,314,770,348),(560,539,731,573)],[(482,389),(1475,389)],(405,176,1547,1460)),
 'b14_bon_producteur':('fb6e4d97',[],[],(405,209,1547,900)),
 'b15_reglements':('9789d667',[(283,1103,433,1260),(828,1103,1066,1260)],[],(176,1300)),
 'b16_saisie':('df61886b',[],[(1435,264),(990,1746)],None),
 'b17_config':('9b44dc5f',[],[(980,465),(565,955),(660,1295)],None),
 'c01_haut':('34dc2c15',[],[(1290,1076),(760,1198),(1150,1572)],None),
 'c02_produits':('24120c3f',[],[(858,735),(1008,735),(1282,760),(915,1690)],(590,176,1365,1790)),
 'c03_erreur':('029396d1',[],[(1222,422),(1015,488)],(590,176,1365,1100)),
 'c04_reglement':('1ab19043',[],[(770,1057),(1330,1352),(1000,1427),(905,1565)],(590,940,1365,1790)),
 'c06_recu':('cc05bceb',[(858,457,1215,491)],[(735,872)],(590,176,1365,960)),
 'b18_dupliquer':('34bf48fd',[],[(690,370),(720,511),(955,551),(870,942),(1700,1127),(1840,1713)],None),
 'c08_bon_papier':('d517ef4e',[],[],(405,209,1547,1790)),
}
def circle(d,x,y,n,s):
    r=int(26*s); d.ellipse((x-r,y-r,x+r,y+r),fill=(232,100,26),outline='white',width=int(4*s))
    t=str(n); w=d.textlength(t,font=F); d.text((x-w/2,y-r*0.85),t,fill='white',font=F)
for nom,(f,masks,pts,vy) in S.items():
    im=Image.open(U+f+'-image.png').convert('RGB'); H=im.size[1]; s=im.size[0]/DW[H]
    for (a,b,c,e) in masks:
        box=tuple(int(v*s) for v in (a,b,c,e)); reg=im.crop(box)
        small=reg.resize((max(1,reg.width//18),max(1,reg.height//18)),Image.BILINEAR).resize(reg.size,Image.NEAREST).filter(ImageFilter.GaussianBlur(6))
        im.paste(small,box)
    d=ImageDraw.Draw(im)
    for i,(x,y) in enumerate(pts,1): circle(d,int(x*s),int(y*s),i,s/1.7)
    x0,y0,x1,y1=CROP[H]
    if vy and len(vy)==4: x0,y0,x1,y1=vy
    elif vy: y0,y1=vy
    im=im.crop(tuple(int(v*s) for v in (x0,y0,x1,y1)))
    im.thumbnail((1800,1800)); im.save('img/%s.jpg'%nom,quality=85)
    print(nom,im.size)
