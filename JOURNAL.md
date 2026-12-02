# Journal des versions et des séances

| Date | Version | Statut | Contenu |
|---|---|---|---|
| 29/11/2026 | — | — | Lancement : mémoire du projet, décisions, catalogue de décembre 2026 en données |
| 29/11/2026 | 0.1 | testée | Première version : console, page publique avec panier, récap, tableaux de bord, export, import décembre |
| 29/11/2026 | 0.2–0.3 | testées | Corrections : numéro de période après le 1er enregistrement (`assign_new_id`), comparaison `periode_id` texte/nombre |
| 29/11/2026 | 0.4 | testée | Lien de commande visible et copiable (encadré orange) dans les pages de gestion |
| 29/11/2026 | 0.5–0.8 | testées | Page de commande : cases compactes, étiquettes « coup de pouce » / « soutien », unité sous la quantité, saisie avec virgule, `panier.js` ; « prix solidaire » → « prix soutien » |
| 29/11/2026 | 0.9 | remplacée | Émojis producteurs / produits (abandonnés en 0.11) |
| 29/11/2026 | 0.10 | intégrée en 0.11 | Catalogue PDF au style de l'asso (polices Londrina Solid / Open Sans, logos) |
| 29/11/2026 | 0.11 | testée | Gentiane papier / numérique ; produits : dupliquer, ▲▼ ; 42 icônes dessinées (remplacent les émojis) |
| 29/11/2026 | 0.12 | testée | Menu déroulant d'icônes, « Compléter les icônes manquantes », PDF bons de commande (1 page / producteur), PDF préparation par lieu |
| 29/11/2026 | 0.13 | testée | « sacs » → « préparation des commandes » (`preparation.html`) |
| 29/11/2026 | 0.14 | testée | Bon de commande papier (PDF) + saisie des commandes papier dans la console |
| 29/11/2026 | 0.15 | validée (installée sur le Paheko du Cri de l'œuf le 30/11) | Bouton PDF hors du soulignement des titres ; prix producteur sur le bon papier ; zip d'installation complète + `INSTALLATION.md` |

| 30/11/2026 | 0.16 | intégrée en 0.17 | En conversion bio ; une ligne vide + « + Ajouter une ligne » (lieux, producteurs) ; plus de textes grisés ; adhésion « souhaite adhérer » (adresse, CP, ville, montant à part) ; iPhone sans zoom, panier fin ; bon papier : cases plus grandes |
| 30/11/2026 | 0.17 | testée | 14 icônes (56 en tout) ; menu de la période (onglets) ; couleurs du logo ; vérification des adhésions dans Paheko (console) |
| 30/11/2026 | 0.18 | testée | Correctif : « Configurer » ne s'ouvrait pas (`$droits` non transmis par `_gestion.html`) |
| 30/11/2026 | 0.19–0.20 | testées | Page de commande : bandeau crème collant par producteur, cartes produits, prix producteur en gras, panier corrigé |
| 30/11/2026 | 0.21–0.23 | testées | Reprendre un producteur / suggestions ; import tableur (.ods/.csv) + gabarit ; page client et bon papier aux couleurs du catalogue ; texte des prix ; sauts de ligne de l'accueil ; BIO/LOCAL/conversion sur le bon papier ; couverture : nouveau logo + 10 logos partenaires ; bloc sous les onglets en 4 lignes |
| 30/11/2026 | 0.24 | validée | Case « Retirer » pour les producteurs (produits supprimés, refusé si commandés ; pas recopiés en duplication) ; suggestions visibles dans Safari |
| 30/11/2026 | 0.25–0.26 | testées | PDF de préparation : cases Préparé / Remis, lignes numérotées et alternées, « Retrait : … » sous le nom ; PDF global de tous les lieux |
| 30/11/2026 | 0.27–0.28 | testées | E-mail de confirmation : contact en bas, copie à l'équipe (fiche membre), réglages dans Configurer ; 0.28 = fausse piste « Outlook » |
| 30/11/2026 | 0.29 | validée | E-mail : vraie cause des lignes recollées (retour à la ligne après une balise), titres en majuscules, plus de traits |
| 30/11/2026 | 0.30 | abandonnée | Import ponctuel des commandes Framasoft de décembre — retiré à la demande de Norbert |
| 30/11/2026 | 0.31 | **validée** par Norbert — code dans `modules/` ; installée sur le Paheko du Cri de l'œuf | Exemple de décembre retiré ; « Compléter les icônes » depuis les autres périodes ; export cumulatif 0.15 → 0.31 |
| 30/11/2026 | 0.32 | testée | Biocoop + logos non déformés, lien fiche membre + e-mail de rappel d'adhésion, cases à droite sur ordinateur, noms des PDF, retours à la ligne du texte d'accueil |
| 30/11/2026 | 0.33 | testée | Correctif : parenthèses dans un `if` ; bouton « Envoyer un rappel » |
| 30/11/2026 | 0.34 | **validée** par Norbert — code dans `modules/` (53 fichiers) ; Andernach en 0.34, Cri de l'œuf en 0.31 → mise à jour préparée | Correctif : accolades dans le SQL du rappel |
## Séance du 29/11/2026 (soir)
- v0.15 validée par Norbert et envoyée sur `main`.
- Planche PDF des icônes (`docs/icones_roue_solidaire_v0.15.pdf`) et source des icônes (`outils/icones.py`) ajoutées.

## Séance du 30/11/2026
- Nouvelle règle : un zip par version + `LISEZMOI.txt` ; tests sur Andernach, installation sur le Cri de l'œuf à la fin.
- Versions 0.16 à 0.24 livrées et testées sur Andernach ; **0.24 validée** → code sur `main` (50 fichiers).
- Difficultés d'installation (pied « 0.4 » de l'accueil jamais mis à jour, lot de nouveaux fichiers absent) : voir les pièges dans `CLAUDE.md`.
- Catalogue d'octobre 2026 (extrait de 3 pages, 2 producteurs) converti au format d'import : `donnees/catalogue_octobre_2026_extrait.json`.
- Suite : 0.25 à 0.29 (préparation, e-mail) ; **0.29 validée** (« on garde cette version ») → `main` (51 fichiers).
- Fin de journée : copie de l'e-mail confirmée ; exemple de décembre retiré ; import des commandes Framasoft fait puis **abandonné** (0.30) ;
  **0.31 validée** et installée sur le Paheko du Cri de l'œuf → `main` (50 fichiers). Modes d'emploi PDF (bénévoles, clients) dans `docs/`.
- Modes d'emploi complétés (vue iPhone, page « Dupliquer ») ; sources dans `outils/mode_emploi/`. Fin de séance (« note dans GitHub »).
- Après-midi : intégration WordPress (note PDF au webmaster), borne de terrain, photos des produits (maquettes, pour plus tard), étude compta (`docs/etudes/`).
- Soir : étude compta en PDF pour le trésorier (il penche pour la façon 2) ; 0.32 → 0.34 validée ; paquet 0.31 → 0.34 pour le Cri de l'œuf.
- 21 h 15 : mise à jour du Paheko du Cri de l'œuf en 0.34 faite par Norbert, tests OK.
- 21 h 50 : **0.35 validée** sur Andernach (« tout marche ») : lien permanent `commander.html` pour le site WordPress → `main` (54 fichiers).
- 22 h 30 : modes d'emploi refaits en **v0.35** (7 nouvelles captures de Norbert, noms floutés) : `docs/mode_emploi_benevoles_v0.35.pdf` (23 p.), `docs/comment_commander_clients_v0.35.pdf` (9 p.). Le Cri de l'œuf est passé en 0.35.
- 22 h 20 : lien permanent `commander.html` envoyé au webmaster du Cri de l'œuf.
- Fin de séance (« note dans GitHub ») : 0.35 sur les deux Paheko, modes d'emploi v0.35, couleurs inchangées ; en attente : trésorier (compta), lien sur le site WordPress, crochets du modèle de rappel sur le Cri.
- 23 h 50 : **0.36** (logos de la couverture) et **0.37** (modifier une commande) **validées** sur Andernach → `main` (55 fichiers). Pas encore sur le Cri : attendre la 0.38 (encaissements réels, demandés par Norbert en se mettant à la place du trésorier).

## Séance du 01/12/2026 (après minuit)
- **0.38** (encaissements réels par commande : complément / rendu après modification, caisses exactes) et **0.39** (journal des encaissements, « Déjà réglé » sur les fiches) testées et **validées** par Norbert → `main`.
- Paquet cumulatif 0.35 → 0.39 pour le Paheko du Cri de l'œuf.
- 0 h 15 : Paheko du Cri de l'œuf passé de 0.35 à 0.39 par Norbert (« tout semble marcher »). 0.40 livrée : bouton « Modifier » dans la liste (demande de Norbert, qui change d'avis : liste un peu plus chargée accepté).
- 0 h 20 : **0.40 validée**, installée sur Andernach et sur le Paheko du Cri de l'œuf → `main`.
- 0 h 25 → 0 h 45 : **0.41** (passer en compta), **0.42** (correctif : pas de filtre `upper`), **0.43** (correctif : `acc_years.status`) → **0.43 validée** sur Andernach → `main` (56 fichiers). Arrêt de la séance (Norbert consulte le trésorier).

## Séance du 01/12/2026 (soir)
- Réponses du trésorier : bouton impayé **oui** (Sandrine en a besoin) ; **créance client au 31/12** (méthode / compte / perte à confirmer).
- 0.44 impayé (erreur « missing closing tag form ») → 0.45 correctif (requêtes raccourcies) ; 0.46 étiquette sous le total ; 0.47 écritures supprimées détectées (testé par Norbert : cadre jaune) ; 0.48 paiement en plusieurs fois → **validées** → `main`.
- 23 h 20 : Paheko du Cri de l'œuf passé de 0.40 à 0.48 (« ça semble bien correspondre à la version Andernach »).

## Séance du 02/12/2026 (nuit)
- Demande d'un module de statistiques (profils par commande, ratios de prix, cagnotte annuelle) : questions / réponses, découpage 0.51 (profils + statistiques) et 0.52 (cagnotte).
- **0.49** : bouton « ☑ proposé / ☐ masqué » par produit, retour sur le produit après « Enregistrer », lien du bon papier sur la page de commande ; **0.50** : la liste des produits garde sa position après un clic → **validées** (02/12, 0 h 10) → `main`.
- Paquet Cri de l'œuf `roue_solidaire_maj_cri_v0.48_vers_v0.50.zip` (3 fichiers à remplacer).
- 0 h 20 : Paheko du Cri de l'œuf passé de 0.48 à 0.50 par Norbert (pendant une saisie de commandes papier par un bénévole, sans gêne).
- 0 h 25 → 0 h 40 : **0.51** profils (Configurer, liste des commandes) + page Statistiques ; **0.52** statistiques par année et toutes périodes (demande de Norbert), bouton sur l'accueil → **validées** → `main` (59 fichiers). Paquet Cri `roue_solidaire_maj_cri_v0.50_vers_v0.52.zip`.
- Réponses du trésorier sur la créance au 31/12 (contre-passation, 411, pas de 654, déclenchement au choix) ; 3 précisions redemandées.

- 0 h 50 : Paheko du Cri de l'œuf passé de 0.50 à 0.52 par Norbert (« sans encombre »).
- 1 h 10 : note aux bénévoles rédigée (nouveautés 0.41 → 0.52 et suite). Fin de séance (« note dans GitHub »).
