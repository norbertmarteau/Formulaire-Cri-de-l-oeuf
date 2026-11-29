# Mémoire du projet Formulaire-Cri-de-l-oeuf (à relire en début de séance)

Module Paheko de **commande en ligne à prix libre** pour **La Roue solidaire**, activité de l'association
**Le Cri de l'œuf**. Responsable du projet : Norbert.

Le dépôt contient :
- `modules/roue_solidaire/` — le module (code livré en .zip à Norbert, **envoyé ici seulement quand une version est validée**)
- `donnees/decembre_2026.json` — le catalogue de décembre 2026 mis en données (source : PDF de l'association)
- `DROITS.md` — matrice des droits (qui voit / fait quoi), à tenir à jour
- `HISTORIQUE.md` — demandes de Norbert, décisions, démarche (le « pourquoi »)
- `JOURNAL.md` — versions et séances
- `A_FAIRE.md` — tâches en attente

**Règle RGPD : aucune donnée personnelle dans ce dépôt** (noms, e-mails, téléphones des clients, exports de commandes).
Le catalogue (producteurs, produits, prix, lieux de livraison) est public : il peut y figurer.

---

## L'association et l'esprit du projet

- Le Cri de l'œuf est une **association d'éducation populaire**. Elle se méfie de l'IA (impact écologique, promotion
  indirecte d'un capitalisme indifférent à ses conséquences sociales, écologiques et politiques). Ce n'est pas l'objet
  du projet, mais c'est une raison de plus pour rester **sobre** : pas de dépendance externe, pas de traceur,
  outils libres (Paheko), pages légères.
- **La Roue solidaire** : achats groupés de produits locaux, une **période de vente par mois** environ, catalogue
  par producteur, livraison sur plusieurs lieux / créneaux.
- **Prix libre encadré**, pour chaque produit trois repères :
  - **prix coup de pouce** = **plancher** (minimum, permet l'accès à toutes et tous) — environ la moitié du prix producteur ;
  - **prix producteur / productrice** (ou « prix coûtant » pour l'hygiène) = prix d'achat par l'asso, le prix juste ;
  - **prix solidaire « et + »** = repère pour donner plus — **pas de plafond**.
  « Certains donnent plus pour que d'autres puissent donner moins » ; l'asso s'inscrit dans le **droit à l'alimentation**.
- Système actuel (2026) : PDF du catalogue sur le site lecrideloeuf.net + formulaire Framasoft à côté
  (adhésion, lieu/date de livraison, puis par producteur : produit, quantité, « mon prix », total).
  Ça marche ; on veut l'améliorer.

## Ce que doit faire le module (décisions du 29/11/2026)

- **Plateforme** : un module Paheko avec **lien public** (le Cri de l'œuf a son Paheko).
  **Essais sur le Paheko d'Andernach** (andernach.paheko.cloud, géré par Norbert).
- **Clients = personnes SANS compte Paheko** (même les adhérents : l'asso n'utilise pas pleinement la gestion des membres).
  Le formulaire demande nom, prénom, e-mail, téléphone, statut d'adhésion :
  « adhérent·e à jour » / « pas sûr·e d'être à jour » / « pas adhérent·e mais souhaite le devenir ».
- **Gestion = uniquement des membres connectés à Paheko** (administrateurs + catégories cochées dans « Configurer »).
- **Côté client** : un **panier** visible avec le **total qui se met à jour** pendant la commande.
- **Prix** : aucun prix proposé par défaut (case vide, la personne choisit). **Sous le coup de pouce → la commande est
  bloquée** avec un message aimable : « Le prix minimum pour ce produit est 1,20 € ». Pas de plafond.
- **Paiement** : la personne **déclare** comment elle réglera : **espèces**, **chèque remis en main propre** ou
  **la Gentiane** (monnaie locale). Les bénévoles encaissent au retrait et **cochent « payé »** dans la console.
- **Date limite** de commande par période ; après, la page publique annonce que les commandes sont closes.
- **Stock** : case facultative par produit. Vide = illimité, **rien affiché**. Stock atteint → seulement « épuisé ».
  **Pas de verrou** sur des commandes simultanées : une tolérance sur le stock annoncé est acceptée.
- **Confirmation** : e-mail récapitulatif **et** récapitulatif à l'écran, imprimable, juste après la commande
  (certains e-mails Paheko n'arrivent pas — constaté sur le Paheko de la colo).
- **Console** : périodes, producteurs / catégories (créables), produits, conditionnements, fourchettes de prix,
  lieux et créneaux ; **passer à une nouvelle période** en dupliquant la précédente.
- **Tableaux de bord** : « le plus et le mieux » — par commande, par produit, par producteur (bon de commande),
  par créneau (préparation des sacs), par mode de paiement, et bilan solidarité (montant payé / coût producteur).
- **Catalogue PDF = option C retenue** : une seule saisie (dans la console) ; le module fabrique **lui-même** le
  catalogue PDF à diffuser. Vérifié dans la doc Brindille : `{{:http type="pdf" inline="catalogue.pdf"}}` en
  **première ligne** d'un squelette convertit la page en PDF à la volée (paheko.cloud/modules-brindille-fonctions).
  À confirmer en vrai sur Andernach.
- Remarque : le PDF de décembre 2026 a été produit avec Canva (métadonnées du fichier), Norbert pense que l'asso
  utilise d'ordinaire des outils libres. Sans importance une fois l'option C en place.

## Modèle de données (module `roue_solidaire`, table `module_data_roue_solidaire`)

- `key="config"` (= `$module.config`) : `cats_gerer` (ids des catégories autorisées à gérer).
- `type="periode"` : titre, livraison (texte), date_limite (`AAAA-MM-JJTHH:MM`), ouverte (0/1), jeton (public),
  intro (Markdown), creneaux `[{id, lieu, adresse, quand}]`, groupes `[{id, nom, lieu}]` (producteurs / catégories, dans l'ordre).
- `type="produit"` : periode_id, groupe (id), ordre, nom, conditionnement, prix_cdp, prix_prod, prix_sol, libelle_prix
  (« prix producteur », « prix productrice », « prix coûtant »…), local, bio, precision (question « à préciser »,
  ex. « Pomme ou pomme-poire ? » → champ obligatoire côté client), description, stock (vide = illimité), actif.
- `type="commande"` : periode_id, jeton (récap public), numero, nom, prenom, email, tel, adhesion, creneau, paiement,
  lignes `[{produit_id, groupe, nom, conditionnement, precision, qte, prix, montant, prix_prod}]`, total, commentaire,
  date, paye (0/1), paye_par, paye_le, rgpd.
- Quantité = nombre d'unités du conditionnement (bouteilles, kg, boîtes…) ; décimales acceptées (kg).
  Prix choisi = **prix unitaire** ; montant de la ligne = quantité × prix.

## Pages prévues (v0.1)

Publiques (par jeton, jamais par id) : `public.html?p=` (commande + panier), `recu.html?c=` (récap imprimable),
`catalogue.html?p=` (PDF).
Gestion (membre connecté + droit « gérer » vérifié dans **chaque** page) : `index.html`, `config.html`,
`periode.html`, `produits.html`, `produit.html`, `commandes.html` (tableaux de bord), `commande.html`,
`export.html` (CSV), `import.html` (catalogue en JSON / exemple de décembre).

## Règles de travail (reprises du projet Paheko-colo, demandées par Norbert)

- **M'interpeller** si une demande est **incohérente** avec ses intentions ou ses demandes précédentes
  (relire ce fichier, `HISTORIQUE.md`, `DROITS.md`) ; le dire **avant** de coder et proposer de trancher.
- **Sécurité des droits sans faille** : droits vérifiés **côté serveur dans chaque page** (actions, exports, inclus,
  URL tapées à la main) ; **refuser par défaut** ; filtrer `$_GET` / `$_POST` (ids, jetons, **montants**,
  quantités) ; ne jamais faire confiance à un id reçu ; pas de données personnelles dans les URL ;
  jetons publics non devinables (`""|uuid`). Les prix et totaux sont **recalculés côté serveur**, jamais repris du navigateur.
- **Ne pas inventer** : si une réponse n'est pas sûre (fonctionnement de Paheko…), le dire et vérifier
  dans la documentation officielle.
- Français, explications simples, interface amicale (pas d'écran d'erreur brut si évitable).
- Livrer un **.zip versionné** ; chaque page affiche « version X.Y » en pied (toujours incrémenter).
- **Dès que Norbert valide une version** : l'envoyer aussitôt sur GitHub (commit « module vX.Y validée » +
  `JOURNAL.md`, `DROITS.md` si les accès changent). Une version livrée mais non validée n'est pas envoyée.

## Pièges Paheko / Brindille (appris sur Paheko-colo, voir son CLAUDE.md pour le détail)

- Fichier **modifié** : Paheko sert l'ancienne version → l'ouvrir dans l'éditeur, **ajouter une ligne vide**,
  Enregistrer. Un **nouveau** fichier est servi tout de suite. Vérifier le pied de version.
- Envoi de fichiers dans le code du module : **15 fichiers max par lot**, vérifier la liste ensuite.
- Pas de **guillemets doubles** dans le SQL d'un `{{#select}}` ; chaque paramètre `:x` doit être utilisé.
- Les `{{:assign}}` faits dans une section sont perdus à la sortie : `{{:assign .="var"}}`.
- `{{:save id=…}}` fusionne ; `replace=true` écrase tout.
- Tout `{{#form on="x"}}` doit avoir `{{:button type="submit" name="x"}}` (jeton anti-CSRF) ; traitement dans la page, pas dans un inclus.
- Cases à cocher / radios : `<label for>` **après** l'`<input>`.
- `{{:http …}}` doit être **tout en haut** du fichier (export CSV, PDF).
- Avant le premier enregistrement, la table du module n'existe pas : tester `$module.table` avant un `#select`.

## Début de séance (« on reprend Formulaire-Cri-de-l-oeuf »)

Récupérer le dépôt, relire `CLAUDE.md`, `DROITS.md`, `A_FAIRE.md` (et `HISTORIQUE.md` si besoin).
Le dépôt `Paheko-colo` sert de référence pour les briques réutilisées (lien public, droits, export, PDF…).

## En fin de séance (« note dans GitHub »)

Mettre à jour `CLAUDE.md`, `DROITS.md`, `HISTORIQUE.md`, `JOURNAL.md`, `A_FAIRE.md` ; puis le sommaire du dépôt `mes-projets`.
