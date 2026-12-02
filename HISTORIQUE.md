# Historique des demandes et décisions

## 29/11/2026 — lancement du projet

- Norbert crée le dépôt pour un nouveau projet : améliorer le système de commande de **La Roue solidaire**
  (Le Cri de l'œuf, association d'éducation populaire).
- Existant : PDF du catalogue + formulaire Framasoft (capture fournie : adhésion, lieu/date de livraison, par producteur :
  produit, quantité, « mon prix entre coup de pouce et solidaire et + », total pour ce produit). Catalogue de décembre 2026 fourni (18 pages).
- Objectifs : côté client, un **panier** et le **total en direct** ; côté gestion, une **console** (produits, fourchettes de prix,
  catégories), des **récapitulatifs par période** et le **passage à une nouvelle période**.
- Choix technique de Norbert : **module Paheko avec lien public**, pour rester dans les outils et principes de l'asso.
  S'inspirer des fonctionnalités construites dans Paheko-colo.
- Le Cri de l'œuf a son Paheko ; **essais sur le Paheko d'Andernach**.
- Clients **sans compte** Paheko (même les adhérents). Gestion **par des membres Paheko** uniquement.
- Prix : d'abord « on ne bloque pas les prix » ; **corrigé par Norbert** : le coup de pouce est un **plancher**, pas de plafond.
  Sous le plancher : **blocage** avec message aimable (formulation préférée). **Aucun prix par défaut.**
- Catalogue : trois options présentées (A : PDF externe + panier ; B : la page est le catalogue ; C : B + PDF généré par le module).
  **Option C retenue.** Doc Brindille vérifiée : la conversion en PDF d'un squelette existe.
- Paiement déclaré par le client : espèces, chèque remis en main propre, **la Gentiane** (monnaie locale) ; les bénévoles
  encaissent et cochent « payé ».
- Date limite de commande : oui. Stock : case facultative, illimité si vide, seulement « épuisé » affiché,
  pas de verrou sur les commandes simultanées (tolérance).
- Confirmation : e-mail + récap imprimable à l'écran.
- Tableaux de bord : « le plus et le mieux ».
- Demande en fin de séance : **première version à partir du PDF de décembre** → catalogue mis en données
  (`donnees/decembre_2026.json`, 12 producteurs / catégories, 82 produits, 6 créneaux).

## 29/11/2026 — après-midi : tests sur Andernach et demandes successives

- Installation : erreurs dues au **nom du module** (`la_roue_solidaire`) puis au **cache** de Paheko (anciens fichiers resservis
  même après suppression du module) ; Norbert confirme que la méthode « ligne vide » fonctionne.
- « Le premier essai est encourageant et correspond bien à nos échanges. »
- Demandes : lien de commande visible dans la console ; cases de saisie plus compactes, plancher au-dessus de la case
  (vide) et soutien en dessous, en étiquettes aux coins peu arrondis ; « min. » → « coup de pouce » ; unité près de la quantité ;
  **« prix solidaire » → « prix soutien » partout**.
- Images : options présentées (émojis / icônes dessinées / photos). D'abord émojis (« pour finaliser rapidement »), puis
  **bascule vers des icônes** (les émojis ne passent pas dans le PDF) ; choix en **menu déroulant**.
- Catalogue PDF : « à rendre plus sympa et raccord avec le design de l'association », s'inspirer du PDF Canva, logo et police
  approchante → polices Londrina Solid / Open Sans (celles du PDF d'origine), logos repris.
- Règlement : ajouter **Gentiane papier ou numérique**.
- Console produits : **dupliquer** un produit et le **reclasser**.
- Récapitulatifs : **PDF 1 page par producteur** ; **1 PDF par lieu de distribution** au lieu de par créneau ;
  « sacs » → « commandes ».
- **Développement important** : bon de commande **papier** à imprimer + **saisie des commandes papier** par les gestionnaires.
- Prix producteur ajouté sur le bon papier. Demande d'installation sur un autre Paheko (zip complet + instructions).
- La v0.10 du catalogue a été « mise de côté » à la demande de Norbert puis intégrée dans la v0.11.

## 29/11/2026 — soir
- Norbert valide la v0.15 (« je valide la 0.15 ») → code sur `main`.
- Demande d'un PDF listant toutes les icônes avec le nom associé dans le menu déroulant → `docs/icones_roue_solidaire_v0.15.pdf`.

## 30/11/2026
- Le module est installé sur l'autre Paheko et fonctionne.
- Nouvelle règle : chaque modification = zip de nouvelle version + `LISEZMOI.txt` pas à pas ; travail sur un seul Paheko,
  installation sur l'autre seulement quand tout sera finalisé.
- Demandes (9 points) : « en conversion bio » ; lignes vides plutôt qu'un bouton (puis **bouton + 1 ligne vide**, après
  avoir signalé la contradiction avec « 3 seulement à la création ») ; retirer le texte grisé « pomme ou pomme-poire » ;
  non-adhérent : coordonnées + **montant d'adhésion à prix libre, noté à part** ; zoom iPhone et barre du total trop grande ;
  case quantité à 4 chiffres ; cases « Mon prix / Total » du bon papier trop petites ; boutons d'ajout à la création et à la duplication.
- Peut-on continuer sans tester ? → oui, versions cumulées (une seule installation).
- Nouvelles icônes : noix entière, cerneaux, fraise, framboise, confitures (fraise, framboise, mûre, neutre), cassis,
  carottes, chou-fleur, poireaux, amande (« oignon » existait déjà).
- Couleurs de la console : d'abord celles du catalogue, puis **celles du logo** (orange œuf, jaune, anthracite, crème) ;
  l'encadré « lien à diffuser » jugé trop gros → **menu de la période** (option B), puis bloc **en plusieurs lignes par fonction**.
- **Vérifier dans Paheko** que l'e-mail correspond à un membre et que l'« Adhésion annuelle » est à jour → console seulement
  (risque de tester l'e-mail d'un tiers côté public), **état actuel**, activité **choisie dans Configurer**. Validé en test.
- Page de commande sur iPhone : producteurs / produits pas assez distincts → **bandeau crème + trait orange, collant** ; cartes.
- Prix producteur en gras. Puis page client et bon papier **à la charte du catalogue** (polices, couleurs des prix) ;
  nouveau texte des prix (fourni par Norbert) ; sauts de ligne dans le texte d'accueil (Norbert mettait des points).
- « Importer un catalogue » (JSON) incompris → expliqué ; Norbert : « ça impose le passage par une IA » → **import tableur
  .ods / .csv avec gabarit vierge** ; JSON déplacé dans Configurer.
- Rappeler un producteur dans une nouvelle période → **suggestions + « Reprendre un producteur » avec ses produits** (option 1+2).
- Couverture du catalogue : valoriser bailleurs et fondations par leurs logos, et nouveau logo du Cri de l'œuf.
- On ne pouvait pas enlever un producteur en préparant une nouvelle période → case **« Retirer »**.
- Frustration à l'installation (versions qui « ne changent pas ») ; Norbert a proposé de me laisser la main : impossible
  (navigateur intégré refusé par Paheko.cloud, pas de Chrome connecté).
- **« je valide cette version » (0.24)** → code sur `main`.
- PDF de préparation par lieu : une case de vérification en bout de ligne pour la personne qui distribue (en plus de celle
  du préparateur), lignes bien distinctes, lieu de livraison sous le nom (« papillons » découpés) ; puis un **PDF global**
  de tous les lieux, comme pour les producteurs.
- E-mail automatique après une commande : copie à rouesolidaire@lecrideloeuf.net, « nous contacter 07 68 185 125 » en fin
  de mail, adresse de réponse rouesolidaire@… « si possible » (pas possible dans Paheko → écrite en clair), présentation
  plus aérée. Plusieurs essais (traits jugés « pas terribles ») → titres en majuscules sans traits. « On garde cette version » (0.29).
- Copie de l'e-mail à l'équipe : fonctionne (fiche membre créée). Avant l'export vers le Cri de l'œuf : vérifier pour ne rien perdre ;
  **se baser sur les données du Cri de l'œuf** (produits et producteurs modifiés par les bénévoles), pas sur Andernach ;
  **retirer l'exemple tiré du PDF**.
- Demande d'importer une fois les commandes de décembre (tableau Framasoft) : un outil d'import a été préparé (0.30), puis
  Norbert l'a **annulé** : « trop risqué », et du code réutilisable pour une seule fois, « c'est trop ». → 0.31 sans import.
- Export 0.15 → 0.31 installé sur le Paheko du Cri de l'œuf ; **« Version 0.31 validée »**.
- Demande d'un **mode d'emploi PDF avec copies d'écran** pour les bénévoles → deux documents (bénévoles / clients), captures
  envoyées par Norbert (ordinateur + e-mail sur iPhone), données personnelles floutées.
- Captures iPhone (Andernach) ajoutées à la fiche clients ; capture de la page « Dupliquer » ajoutée au guide des bénévoles.
- Remarque faite à Norbert : le texte d'accueil de décembre contient encore des lignes « . » (aération) devenues inutiles.
- « note dans GitHub » : sources des modes d'emploi versées dans `outils/mode_emploi/` (captures floutées seulement).
- 30/11 après-midi : Norbert rouvre la question des commandes de décembre (peur des bugs) → analyse sans code : la saisie papier
  existante suffit ; points à surveiller (règlement obligatoire, e-mail envoyé si saisi, prix ≥ coup de pouce, doublons,
  produits renommés, stock). **Décision : les bénévoles saisiront eux-mêmes les commandes avec « Saisir une commande papier »**
  (peu de commandes, « un exercice intéressant »). Pas de nouveau code.
- Intégration au site WordPress : 3 options (bouton, lien fixe, iframe) → note PDF pour le webmaster, qui choisira.
- 30/11 soir : Norbert retient le **lien permanent** (option 2) → `commander.html` (v0.35) : mène à la période ouverte
  (avant la date limite ; si plusieurs : date limite la plus proche), sinon « Pas de commande en cours ». Encadré sur l'accueil de la console.
- Idée d'une borne de commande transportable pour le terrain : analysée (internet obligatoire, confidentialité entre personnes,
  e-mail) ; pas de développement pour l'instant.
- Photos des produits : 3 maquettes sur un canevas Design ; « séduisant, on garde l'idée pour plus tard ».
- Le trésorier demande que le module saisisse des écritures dans la compta de Paheko → étude (API, 3 façons de faire,
  questions) dans `docs/etudes/compta_paheko.md` ; « met ça en mémoire / note dans GitHub ». Rien de codé.
- Soir du 30/11 : le trésorier préfère la **façon 2** (bouton « Passer en compta »), « on verra plus tard » ; PDF de l'étude envoyé.
- Demandes : logo Biocoop ; Halpades déformé ; lien vers la fiche membre et **e-mail de rappel d'adhésion envoyé par le module**,
  avec un **modèle réglable dans Configurer** (idée de Norbert) ; cases à droite sur ordinateur (sans toucher au téléphone) ;
  noms de PDF différents (abréviations + date) ; retours à la ligne du texte d'accueil sans les points.
- Tests sur Andernach : 2 plantages corrigés (0.33, 0.34) ; « tout marche » → **0.34 validée** ; mise à jour du Cri de l'œuf préparée.
- Question des couleurs : la différence Andernach / Cri de l'œuf vient de la personnalisation de chaque Paheko, pas du module.
- 30/11, 22 h : **couleurs inchangées** (le menu, les titres et les tableaux suivent la personnalisation de chaque Paheko) ; compta : on attend toujours le trésorier.
- 30/11, 22 h 30 : modes d'emploi refaits en v0.35 à partir de 7 captures de Norbert (dont 2 d'Andernach pour le rappel) ; lien permanent envoyé au webmaster.
- 30/11, 23 h : modifier une commande (bénévoles seulement, bouton sur la page d'une commande, liste inchangée), client prévenu par e-mail (case cochée d'office), possible après la date limite. Réponses du trésorier (compta façon 2, chèques 5112, adhésions encaissées avec la commande → 756, droits = administrateurs).
- 30/11, 23 h 50 : Norbert, « à la place du trésorier » : une commande payée puis modifiée fausse le suivi de caisse → **encaissements réels** par commande (0.38) avant la compta (0.39).
- 01/12, 0 h : Norbert peinait à avoir une vue d'ensemble (modifications, changements de mode, remboursements) → principe expliqué : la compta ne regarde que les mouvements d'argent ; ajout du journal des encaissements et de l'historique sur les fiches de retrait (0.39).
- 01/12, 0 h 25 : « Passer en compta » codé (façon 2) ; Norbert trouve la page « bien conçue ». Questions ouvertes pour le trésorier : impayés (bouton « abandonner ») et créances clients au 31/12 (commandes de décembre payées en janvier). Norbert préfère s'arrêter (« il est tard, peur de faire des bêtises ») : reprise précise dans `A_FAIRE.md` (« REPRENDRE ICI »).
- 01/12, soir : Norbert « pas assez calé en compta » demande les sources d'erreur → explication (saisie bénévole, caisse à recompter après chaque distribution, journal ; seul vrai piège : écriture supprimée dans Paheko → contrôle ajouté en 0.47). Paiement partiel demandé par Norbert (0.48). Message au trésorier rédigé pour les créances au 31/12.
- 02/12, nuit : demande de **statistiques** pour les financeurs : un « profil » par commande, noté après coup par les bénévoles seulement
  (jamais visible du client, ni dans le récap, l'e-mail, les PDF ou l'export CSV ; aucun lien avec la fiche membre) ; deux listes
  réglables dans Configurer, un choix chacune : « Logement / accompagnement » (Halpades, SA Mont-Blanc, Autre bailleur, Maison des familles,
  Secours Catholique, Centres sociaux, Extérieur) et « Dispositif » (Ordonnances vertes…) ; menus dans la liste des commandes ;
  profil reproposé d'après la commande précédente du même e-mail ; on compte des **commandes** (pas des personnes) ; page Statistiques
  (camemberts SVG : profils, ratios prix payé / prix producteur). Puis **cagnotte annuelle** (année civile) : report N-1 saisi + bilans
  solidarité des périodes, note sur l'usage d'un excédent. Ordonnances vertes : les bénéficiaires paient eux-mêmes (Gentiane numérique),
  pas de mode « pris en charge ». Avant cela : 0.49 / 0.50 (produits proposés / masqués, bon papier sur la page de commande).


- 02/12, 0 h 20 : **réponses du trésorier sur la créance au 31/12** : méthode **a) contre-passation** (il pratique déjà les extournes) ;
  compte **411** ; **pas d'écriture de perte** en 654 (au besoin à la main). Il garde environ un mois avant de clôturer l'exercice et
  veut **choisir lui-même quand** passer la créance et sa contre-passation (pas d'automatisme au 31/12).
- 02/12, 0 h 55 : **précisions du trésorier (créance au 31/12)** : 1) d'accord pour couper les ventes par année d'encaissement
  (encaissements de 2026 passés en janvier → écriture datée du 31/12/2026) ; 2) une commande compte pour l'année de sa **LIVRAISON**
  (pas de sa date de commande) : producteurs payés et banque alimentée après livraison ; 3) l'exercice 2027 sera créé avant.
  Il demande si le module repart à zéro à chaque année : non, il garde tout l'historique et ne dépend pas des exercices (réponse donnée).
  → à prévoir : une **vraie date de livraison** par période (aujourd'hui texte libre), utilisée par la créance (et l'année des statistiques / cagnotte).
- 02/12, 1 h 20 : remarque des bénévoles : **une seule liste** de profils (logement / accompagnement + dispositifs ensemble) et un camembert
  unique « part de chaque groupe ». Notée, à traiter plus tard ; question ouverte : que faire d'une commande à la fois « Halpades » et « Ordonnances vertes » ?

