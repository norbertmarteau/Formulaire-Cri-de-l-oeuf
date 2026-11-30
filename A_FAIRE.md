# À faire

## v0.15 — validée le 29/11/2026
- [x] Code envoyé sur `main`
- [ ] Corriger le texte d'accueil de la période de décembre (contient encore « prix solidaire », redit la page « Quels prix ? »)
- [ ] À surveiller en usage réel : affichage sur iPhone, arrivée des e-mails récapitulatifs

## v0.31 — validée le 30/11/2026
- [x] Code envoyé sur `main` ; modes d'emploi PDF dans `docs/`
- [ ] Mode d'emploi : ajouter des captures iPhone de la page de commande (fiche clients) et une capture de « Dupliquer » si Norbert les envoie
- [ ] Mettre à jour les modes d'emploi à chaque changement visible de la console

## v0.29 — validée le 30/11/2026
- [x] Code envoyé sur `main`
- [ ] Sur chaque Paheko : fiche membre « Roue solidaire » (rouesolidaire@lecrideloeuf.net) + Configurer (téléphone, e-mail, copie)
- [ ] Vérifier que la copie à l'équipe arrive bien (et que l'e-mail client reste lisible sur ordinateur et téléphone)

## v0.24 — validée le 30/11/2026
- [x] Code envoyé sur `main`
- [ ] Confirmer que Paheko accepte le fichier `gabarit_produits_roue_solidaire.ods` dans le code du module (sinon retirer son lien
  de `import_tableur.html` et garder le .csv) ; supprimer `sacs.html` restant sur Andernach
- [ ] Mettre « version X.Y » à jour sur **toutes** les pages au prochain export complet (pieds disparates : 0.15 à 0.24)
- [ ] Petit bouton ▾ à côté du champ « Nouveau producteur » (ajouté par Paheko ?) : à vérifier s'il gêne
- [ ] Page « Saisir une commande papier » : même présentation que la page client (bandeaux, cartes) si demandé
- [ ] Vérification d'adhésion : pas dans l'export tableur (non demandé)

## Installation ailleurs
- [x] Installation sur le Paheko du Cri de l'œuf : faite par Norbert le 30/11/2026 (v0.15), le module fonctionne
- [x] Export cumulatif 0.15 → 0.31 installé sur le Paheko du Cri de l'œuf (30/11/2026)
- [ ] Vérifier sur le Cri de l'œuf que les 4 anciens fichiers sont supprimés (`panier.js`, `_lien.html`, `_exemple_decembre_2026_v2.html`, `_mail.tpl`)
  et que la liste compte 50 fichiers

## Plus tard (idées / demandes)
- [ ] Modifier une commande côté gestion (ajout / retrait de lignes)
- [ ] Effacement RGPD des coordonnées des clients après une période (bouton dans la console)
- [ ] Page « Icônes » pour les administrateurs : ajouter une icône en collant un tracé SVG (bibliothèque libre type Tabler, MIT) — proposée, non demandée
- [ ] Nouvelles icônes à dessiner à la demande (ajouter dans `outils/icones.py`, puis `outils/gen_icones.py`)
- [ ] Exporter les produits d'une période au format du gabarit (aller-retour tableur) — idée, non demandée
- [ ] Photos des produits (vérifier ce que permet un module Paheko)
- [ ] Lien éventuel avec la compta Paheko (recettes de la période)
