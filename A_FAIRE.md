# À faire

## v0.15 — validée le 29/11/2026
- [x] Code envoyé sur `main`
- [x] Texte d'accueil de décembre : vérifier « prix solidaire » → « prix soutien » (les points : voir v0.34)
- [ ] Commandes de décembre (formulaire Framasoft) : saisie par les bénévoles avec « Saisir une commande papier »
  (laisser l'e-mail vide pour ne pas envoyer de confirmation ; règlement obligatoire ; prix ≥ coup de pouce ; repérer les doublons)
- [ ] À surveiller en usage réel : affichage sur iPhone, arrivée des e-mails récapitulatifs

## v0.34 — validée le 30/11/2026
- [x] Code envoyé sur `main` (53 fichiers) ; installée sur Andernach
- [x] Installée sur le Paheko du Cri de l'œuf (paquet 0.31 → 0.34), tests OK (30/11/2026)
- [x] Retirer les lignes « . » du texte d'accueil de décembre (et de sa copie) sur le Cri de l'œuf — fait (capture du 30/11, 22 h)
- [x] Modes d'emploi mis à jour en v0.35 (30/11 au soir) : fiche membre, rappel d'adhésion + modèle, noms des PDF, texte d'accueil,
  page de commande sur ordinateur, Biocoop, lien permanent. (Captures c03 erreur / c04 bas de page : encore l'ancienne mise en page ordinateur.)
- [ ] Cri de l'œuf, Configurer › rappel d'adhésion : enlever les crochets autour de l'adresse du lien d'adhésion.
- [x] Couleurs : **on ne bouge pas** (décision du 30/11 à 22 h) — chaque Paheko garde sa personnalisation.

## v0.31 — validée le 30/11/2026
- [x] Code envoyé sur `main` ; modes d'emploi PDF dans `docs/`
- [x] Fiche clients : captures iPhone ajoutées (30/11/2026)
- [x] Mode d'emploi des bénévoles : capture de « Dupliquer » ajoutée (30/11/2026)
- [ ] Mettre à jour les modes d'emploi à chaque changement visible de la console

## v0.29 — validée le 30/11/2026
- [x] Code envoyé sur `main`
- [x] Cri de l'œuf : fiche membre « Roue solidaire » + Configurer (téléphone, e-mail, copie) — copie reçue, e-mail lisible sur iPhone (30/11/2026)

## v0.24 — validée le 30/11/2026
- [x] Code envoyé sur `main`
- [ ] Confirmer que Paheko accepte le fichier `gabarit_produits_roue_solidaire.ods` dans le code du module (sinon retirer son lien
  de `import_tableur.html` et garder le .csv)
- [x] `sacs.html` n'est plus sur Andernach (vérifié par Norbert le 30/11/2026)
- [ ] Mettre « version X.Y » à jour sur **toutes** les pages au prochain export complet (pieds disparates : 0.15 à 0.34)
- [ ] Petit bouton ▾ à côté du champ « Nouveau producteur » (ajouté par Paheko ?) : à vérifier s'il gêne
- [ ] Page « Saisir une commande papier » : même présentation que la page client (bandeaux, cartes) si demandé
- [ ] Vérification d'adhésion : pas dans l'export tableur (non demandé)

## Installation ailleurs
- [x] Installation sur le Paheko du Cri de l'œuf : faite par Norbert le 30/11/2026 (v0.15), le module fonctionne
- [x] Export cumulatif 0.15 → 0.31 installé sur le Paheko du Cri de l'œuf (30/11/2026)
- [x] Cri de l'œuf : 4 anciens fichiers supprimés, liste = 50 fichiers (vérifié par Norbert le 30/11/2026)

## Plus tard (idées / demandes)
- [ ] **Compta** (demande du trésorier) : étude faite (`docs/etudes/compta_paheko.md`) ; attendre les réponses du trésorier
  (7 questions + version de Paheko) ; puis récapitulatif comptable par période, puis bouton « Passer en compta »
  (PDF de l'étude envoyé au trésorier le 30/11 ; il penche pour la façon 2)
- [x] Modifier une commande côté gestion : v0.37 (validée le 30/11). Mode d'emploi à compléter (bouton « Modifier », FAQ « Je me suis trompé·e »).
- [x] **v0.38 encaissements + v0.39 journal / historique sur les fiches : validées le 01/12** (validé par Norbert le 30/11, 23 h 50) : liste des encaissements par commande (montant, mode, date, qui),
  complément / à rendre après modification d'une commande payée ; règlements et compteurs = encaissements réels ; puis compta en 0.39.
  Installer 0.37 + 0.38 ensemble sur le Cri de l'œuf.
- [ ] Effacement RGPD des coordonnées des clients après une période (bouton dans la console)
- [ ] Page « Icônes » pour les administrateurs : ajouter une icône en collant un tracé SVG (bibliothèque libre type Tabler, MIT) — proposée, non demandée
- [ ] Nouvelles icônes à dessiner à la demande (ajouter dans `outils/icones.py`, puis `outils/gen_icones.py`)
- [ ] Exporter les produits d'une période au format du gabarit (aller-retour tableur) — idée, non demandée
- [ ] Photos des produits — **idée retenue pour plus tard** (30/11/2026). Maquettes sur le canevas Design
  « Roue solidaire — photos des produits (propositions) » : https://claude.ai/artifact/R2pNj4DzdarBmphweYyQ31
  (A vignette, B grande photo, C photo à la demande + photo du producteur ; préférence de Claude : C, ou A en chargement progressif).
  Avant de coder : vérifier dans la doc Paheko l'envoi / l'affichage public d'images par un module ; photos réduites (~800 px,
  < 100 Ko) ; facultatives (l'icône reste) ; accord des producteurs pour les photos de personnes.
- [ ] Borne de commande transportable (idée du 30/11) : niveau 1 conseillé d'abord (QR code + tablette avec un·e bénévole) ;
  page « borne » (retour au formulaire vide, e-mail facultatif) seulement si besoin réel.
- [x] Site WordPress : **lien permanent retenu** (option 2) → `commander.html` en v0.35, validée sur Andernach le 30/11.
- [x] 0.35 installée sur le Paheko du Cri de l'œuf (30/11). - [x] Lien permanent envoyé au webmaster par Norbert (30/11, 22 h 20) : reste à le voir en place sur le site. Lien
  `https://le-cri-de-l-oeuf.garradin.eu/m/roue_solidaire/commander.html` (bouton « Copier le lien permanent » ;
  ⚠ la note PDF au webmaster contenait une faute dans l'adresse, « le-cri-de-loeuf »).

## Prochaine version
- [x] Installé 0.35 → 0.39 sur le Paheko du Cri de l'œuf (01/12, OK) (paquet `roue_solidaire_maj_cri_v0.35_vers_v0.39.zip`).
- [x] 0.40 : bouton « Modifier » sous « Voir » dans la liste des commandes (validée et installée sur les deux Paheko le 01/12).
- [x] **0.41 → 0.43 « Passer en compta »** validée sur Andernach le 01/12 (0 h 45) (façon 2, réponses du trésorier dans `docs/etudes/compta_paheko.md`) : ventes 707 + adhésions 756 par caisse
  (530, 5112, 530GEN, 512GEN) à partir des mouvements non passés ; achats 607 / 401xx par producteur (montant et date de facture saisis) ;
  projet RS ; administrateurs seulement ; correspondance producteur → 401 dans Configurer.
- [ ] Modes d'emploi : modifier une commande, encaissements (complément / rendu), journal, fiches.

## ▶ REPRENDRE ICI (arrêt le 01/12/2026 à 0 h 45, Norbert consulte le trésorier)
- [x] Impayé — abandonner (0.44/0.45), étiquette sous le total (0.46), écritures supprimées (0.47), paiement en plusieurs fois (0.48) :
  **validés le 01/12**.
- [x] Installé 0.40 → 0.48 sur le Paheko du Cri de l'œuf (01/12, 23 h 20, OK) (paquet `roue_solidaire_maj_cri_v0.40_vers_v0.48.zip`).
- [ ] **Créance client au 31/12** : réponses reçues le 02/12 (contre-passation, 411, pas de 654, déclenchée quand le trésorier le décide)
  → bloc « Fin d'exercice » sur la page compta ; 3 précisions demandées (date des encaissements de décembre passés en janvier,
  commandes concernées, exercice 2027 ouvert) → réponses le 02/12 : coupe par année d'encaissement OK, année = LIVRAISON
  (ajouter une date de livraison à la période), 2027 sera créé. À faire avant fin décembre.
- [ ] (ancien) **Réponses du trésorier** :
  1. Impayés : ajouter un bouton « Impayé — abandonner » sur la page d'une commande (retire du reste à encaisser, marque
     « impayé » + date + qui, total des impayés de la période, aucune écriture) ?
  2. Fin d'exercice : commandes de décembre payées en janvier → a) on reste « à l'encaissement » (simple, actuel) ou
     b) créances clients (411) au 31/12, soldées au paiement ?
  3. Qu'il essaie la page « Passer en compta » (sur Andernach ou avec Norbert) avant l'installation sur le Cri.
- [x] (remplacé par le paquet 0.40 → 0.48) Installer 0.41 → 0.43 sur le Paheko du Cri de l'œuf (paquet cumulatif 0.40 → 0.43 à préparer : `compta.html` nouveau,
  `commandes.html` et `commande.html` à remplacer) — après l'avis du trésorier.
- [ ] Sur Andernach : supprimer les écritures d'essai créées par les tests de la page compta.
- [ ] Vérifier sur le Cri que les comptes 401… sont bien proposés pour chaque producteur (libellé du compte = nom du producteur).
- [ ] Modes d'emploi : modifier une commande, encaissements (complément / rendu), journal, fiches, page compta (trésorier).

## ▶ REPRENDRE ICI (02/12/2026)
- [x] 0.49 / 0.50 validées sur Andernach (02/12) → `main`.
- [x] Paquet `roue_solidaire_maj_cri_v0.48_vers_v0.50.zip` installé sur le Paheko du Cri de l'œuf (02/12, 0 h 20).
- [x] **0.51 / 0.52** profils + statistiques (période, année, toutes périodes) : validées le 02/12 → `main`.
- [x] `roue_solidaire_maj_cri_v0.50_vers_v0.52.zip` installé sur le Paheko du Cri de l'œuf (02/12, 0 h 50).
- [ ] Cri de l'œuf : vérifier que les listes de profils ont été enregistrées dans Configurer.
- [ ] **0.53** : cagnotte annuelle (année civile, report N-1 saisi, Σ bilans solidarité, note sur l'excédent).
- [ ] Modes d'emploi : profils et statistiques.
- [ ] Modes d'emploi : ajouter le bouton « proposé / masqué » des produits.
- [ ] **0.53** : dans les e-mails (`_mail_v4.tpl`), phrase en haut : « Pour toute réponse, écrivez à <contact_email> (et non en répondant
  à ce message) » — remarque de Norbert le 02/12 : « Répondre » va vers contact@ (adresse de l'association dans Paheko, non réglable
  par un module, revérifié dans la doc). Configurer du Cri : contact = rouesolidaire@ (vérifié, capture du 02/12). Piste : règle de
  transfert « Roue solidaire » dans la messagerie de contact@.
- [ ] **Remarque des bénévoles (02/12, 1 h 20)** — à traiter plus tard :
  « Pour le profil des personnes, je mettrai logement/accomp avec la liste dispositif. Une seule liste suffit.
  Je vois ensuite un camembert qui permet de voir la part de chaque groupe : 10 % avec la Maison des familles,
  5 % avec Ordonnances vertes, 20 % Halpades, 15 % SA Mont-Blanc… »
  → À trancher avant de coder (contraire au choix du 02/12 de deux listes) : une personne peut être à la fois dans un logement
  (ex. Halpades) ET dans un dispositif (ex. Ordonnances vertes) ; avec une seule liste à un choix, il faudrait en choisir un seul
  (ou passer à plusieurs cases cochées, mais alors les % d'un camembert ne font plus 100 %). Profils déjà saisis à reprendre
  (fusion `profil_log` / `profil_disp`).

### Ordre proposé pour la prochaine séance
1. Remarques des bénévoles (à lire d'abord).
2. 0.53 : date de livraison des périodes (année = livraison, aussi pour les statistiques) + coupe des ventes au 31/12 + bloc « Fin d'exercice »
   (créance 411 au 31/12, contre-passation au 01/01, exercice 2027 vérifié, paiement en avance d'une commande livrée l'année suivante signalé)
   + phrase « Pour toute réponse, écrivez à … » en haut des e-mails.
3. 0.54 : cagnotte annuelle.
4. Modes d'emploi.

