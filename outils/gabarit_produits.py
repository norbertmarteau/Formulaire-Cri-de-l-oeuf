import importlib.util
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.utils import get_column_letter
spec=importlib.util.spec_from_file_location('ic','outils/icones.py'); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
labels=[v[0] for v in m.I.values()]
COLS=[('Producteur',26,'Nom du producteur ou de la catégorie (ex. « Didier Bunaz », « Produits d\'hygiène »). Obligatoire.'),
('Lieu du producteur',20,'Ex. « Cruseilles (74) ». Facultatif ; il suffit de le remplir sur la première ligne du producteur.'),
('Produit',34,'Nom du produit. Obligatoire.'),
('Conditionnement',18,'Ex. « 1 litre », « pot de 230 g », « au kg ». La quantité commandée compte des unités de ce conditionnement.'),
('Prix coup de pouce',13,'Prix minimum (plancher), en euros. Obligatoire.'),
('Prix producteur',13,'Prix d\'achat par l\'association, en euros. Obligatoire.'),
('Prix soutien',13,'Repère « et + », en euros. Obligatoire.'),
('Libellé du prix',18,'Facultatif : « prix producteur » par défaut ; sinon « prix productrice », « prix coûtant »…'),
('Local',8,'Oui / Non'),('Bio',8,'Oui / Non'),('En conversion bio',11,'Oui / Non'),
('À préciser',30,'Question posée au client, ex. « Pomme ou pomme-poire ? » (réponse obligatoire). Vide si rien à préciser.'),
('Description',30,'Texte court facultatif affiché sous le produit.'),
('Stock',8,'Nombre maximum d\'unités (vide = illimité, rien n\'est affiché).'),
('Icône',22,'Facultatif : nom de l\'icône tel qu\'il apparaît dans le menu (voir l\'onglet « Icônes »).')]
wb=Workbook(); ws=wb.active; ws.title='Produits'
vert=PatternFill('solid',fgColor='4E7F2A'); fin=Side(style='thin',color='CCCCCC')
for i,(n,w,a) in enumerate(COLS,1):
    c=ws.cell(1,i,n); c.font=Font(bold=True,color='FFFFFF'); c.fill=vert; c.alignment=Alignment(wrap_text=True,vertical='center',horizontal='center')
    ws.column_dimensions[get_column_letter(i)].width=w
ws.row_dimensions[1].height=32; ws.freeze_panes='A2'
for r in range(2,302):
    for col in (5,6,7): ws.cell(r,col).number_format='0.00'
dv=DataValidation(type='list',formula1='"Oui,Non"',allow_blank=True); ws.add_data_validation(dv)
for col in (9,10,11): dv.add(f'{get_column_letter(col)}2:{get_column_letter(col)}301')
ic=wb.create_sheet('Icônes'); ic['A1']='Icône (nom à recopier dans la colonne « Icône »)'; ic['A1'].font=Font(bold=True)
for i,l in enumerate(labels,2): ic.cell(i,1,l)
ic.column_dimensions['A'].width=40
dvi=DataValidation(type='list',formula1=f"'Icônes'!$A$2:$A${len(labels)+1}",allow_blank=True); ws.add_data_validation(dvi); dvi.add('O2:O301')
aide=wb.create_sheet('Mode d\'emploi')
lignes=['GABARIT D\'IMPORT DES PRODUITS — La Roue solidaire','',
'1. Remplir l\'onglet « Produits » : une ligne par produit (et par conditionnement : un même produit en 25 cl et en 50 cl = 2 lignes).',
'2. Les produits d\'un même producteur peuvent se suivre ; ils seront affichés dans l\'ordre des lignes.',
'3. Enregistrer le fichier (format .ods, ou .csv si besoin), puis dans la console : Produits › « Importer des produits (tableur) ».',
'4. Les produits sont AJOUTÉS à la période choisie. Un producteur qui existe déjà dans la période (même nom) est réutilisé ; sinon il est créé.',
'5. Vérifier ensuite la liste des produits ; les prix et les icônes se modifient comme d\'habitude.','',
'Ne pas changer les titres de la première ligne de l\'onglet « Produits ». Les prix se tapent en euros (1,20 ou 1.20).','',
'Colonnes :']+[f'• {n} : {a}' for n,_,a in COLS]+['','Exemple :',
'Didier Bunaz | Cruseilles (74) | Jus de pomme ou pomme-poire | 1 litre | 1,20 | 2,40 | 2,65 | | Oui | Non | Non | Pomme ou pomme-poire ? | | | Jus']
for i,l in enumerate(lignes,1): aide.cell(i,1,l)
aide['A1'].font=Font(bold=True,size=13); aide.column_dimensions['A'].width=140
wb.save('gabarit_produits_roue_solidaire.xlsx')
import csv
with open('gabarit_produits_roue_solidaire.csv','w',newline='',encoding='utf-8-sig') as f: csv.writer(f,delimiter=';').writerow([c[0] for c in COLS])
print(len(labels))
