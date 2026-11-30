# Fabriquer les modes d'emploi (PDF)

- `img/` : captures **déjà recadrées et floutées** (noms, e-mails, liens `recu.html?c=`), avec repères numérotés.
  Les captures d'origine de Norbert ne sont **pas** dans le dépôt (données personnelles).
- `prepare.py` : recadrage + floutage + repères à partir des captures d'origine (chemins `/mnt/user-data/uploads/…` de la séance ;
  coordonnées en pixels « affichés », largeur 1974 / 2072 / 2318 selon la taille de la capture). À adapter pour de nouvelles captures.
- `prepare_v035.py` : même chose pour les captures de la 0.35 (largeur 3378 px pour 1960 affichés) ; floute aussi les noms de test.
- `gen.py` : texte des deux documents → `guide_benevoles.html` et `fiche_clients.html`.
- `commun.css` : mise en page A4 (polices Londrina Solid / Open Sans, couleurs du catalogue).

Fabrication (depuis ce dossier) :
1. extraire les polices du module, et préparer le logo **à fond transparent** (`logo_transparent.png`, fond blanc retiré,
   intérieur des lettres compris) :
   `python3 -c "import re;M='../../modules/roue_solidaire/';open('polices.css','w').write(re.search(r'<style>(.*?)</style>',open(M+'_polices.html').read(),re.S).group(1))"`
   puis `python3 -c "import base64;open('logo.txt','w').write('data:image/png;base64,'+base64.b64encode(open('logo_transparent.png','rb').read()).decode())"`
2. `python3 gen.py`
3. `python3 -c "from weasyprint import HTML; [HTML(n+'.html',base_url='.').write_pdf(n+'.pdf') for n in ['guide_benevoles','fiche_clients']]"`
4. copier les PDF dans `docs/` (`mode_emploi_benevoles_vX.Y.pdf`, `comment_commander_clients_vX.Y.pdf`).

Règle : toute nouvelle capture est **floutée** avant d'entrer dans `img/` (noms, e-mails, téléphones, liens personnels),
et la barre du navigateur est retirée.
