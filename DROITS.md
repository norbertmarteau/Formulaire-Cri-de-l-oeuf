# Matrice des droits — module « Roue solidaire »

Principe : **refuser par défaut**. Chaque page vérifie elle-même les droits côté serveur.

| Qui | Comment il est reconnu | Ce qu'il peut faire |
|---|---|---|
| **Public** (client, sans compte) | lien `public.html?p=<jeton de la période>` | voir le catalogue de la période **ouverte** et avant la date limite, passer une commande, télécharger le catalogue PDF (`catalogue.html?p=`) et le **bon de commande papier vierge** (`bon_papier.html?p=`, sans aucune donnée personnelle) |
| **Public — lien permanent** | `commander.html` (sans paramètre) | rien d'autre qu'une **redirection** vers `public.html?p=` de la période ouverte (avant la date limite), ou la page « Pas de commande en cours » (téléphone / e-mail de contact de l'asso) ; aucune donnée personnelle |
| **Client ayant commandé** | lien `recu.html?c=<jeton de la commande>` (dans l'e-mail et à l'écran) | revoir / imprimer **sa** commande. Pas de modification ni d'annulation en ligne |
| **Membre Paheko sans droit** | connecté, catégorie non cochée | rien : message « réservé aux bénévoles de la Roue solidaire » |
| **Gestionnaire** | connecté + administrateur Paheko (membres ou configuration) **ou** catégorie cochée « Gérer » | périodes, producteurs (reprendre d'une période passée, retirer), produits (dupliquer, réordonner, icônes, import tableur), prix, créneaux, import JSON ; **voir l'état d'adhésion Paheko des clients** (à jour / expirée / sans adhésion / e-mail non trouvé) ; **lien vers la fiche membre** (la page de Paheko applique ses propres droits) ; **envoyer l'e-mail de rappel d'adhésion** (`rappel.html`) à un client dont l'adhésion est expirée ou absente ; voir toutes les commandes, tableaux de bord, export CSV, PDF bons de commande producteurs et préparation des commandes par lieu ; **saisir une commande papier** (`saisie.html`, même hors délai) ; **modifier une commande** (`modifier.html`, 0.37) ; cocher « payé » ; **noter le profil d'une commande** (statistiques, 0.51) et voir les **statistiques** (0.51–0.52) ; supprimer une commande |
| **Trésorier** (admin Paheko **et** écriture en comptabilité) | `perm_config` ou `perm_users` = 9 **et** `perm_accounting` ≥ 2 | **Passer en compta** (`compta.html`) : écriture des encaissements non passés, dettes producteurs, réglages des comptes |
| **Administrateur Paheko** | `perm_users` ou `perm_config` = 9 | comme gestionnaire + page « Configurer » (catégories, activité d'adhésion, e-mails, **modèle du rappel d'adhésion**, lien vers l'import JSON) |

Points de vigilance :
- jetons publics = `uuid` (non devinables) ; aucun id de commande dans une URL publique ;
- prix, quantités, produits, créneau, paiement **revérifiés côté serveur** (produit de la bonne période, prix ≥ coup de pouce,
  quantité > 0, créneau existant, mode de paiement de la liste) ; les montants sont recalculés côté serveur ;
- commande refusée si la période est fermée ou la date limite dépassée ;
- la vérification d'adhésion (`_verif_adhesion.html`, `_verif_brut.html`) revérifie le droit « gérer » elle-même et n'est
  **jamais** affichée côté client (sinon n'importe qui pourrait tester si un e-mail est adhérent) ;
- import tableur : le fichier est lu dans le navigateur, **tout est revérifié côté serveur** (noms, prix > 0 arrondis, cases,
  icônes `[a-z_]`, stock ≥ 0, 500 lignes max) ; « Reprendre » et « Retirer » revérifient période et producteur côté serveur ;
- fichiers statiques sans donnée (`commande.js`, `import_tableur.js`, `polices.css`, gabarit `.ods`) : accessibles sans connexion,
  comme `commande.js` (rien de personnel) ; `gabarit.html` (CSV vierge) réservé aux gestionnaires.

## Historique

- 02/12/2026 (v0.51 et v0.52 validées) : **nouvel accès**, réservé aux gestionnaires : **profil des commandes** (« Logement / accompagnement »,
  « Dispositif », dont Ordonnances vertes) choisi dans la liste des commandes, et page **`statistiques.html`** (période, année, toutes les
  périodes ; aucun nom, des nombres de commandes et des montants). Valeurs revérifiées côté serveur (liste de Configurer, valeur déjà
  enregistrée ou vide ; commandes de la période seulement). Le profil n'est **jamais** montré au client (page de commande, récapitulatif,
  e-mail), ni dans les PDF ni dans l'export CSV ; aucun lien avec la fiche membre. Les deux listes se règlent dans Configurer (administrateurs).
  Le profil est reproposé d'après la dernière commande de la même adresse e-mail (visible des seuls gestionnaires).

- 02/12/2026 (v0.49 et v0.50 validées) : aucun nouvel accès. Bouton « proposé / masqué » dans la liste des produits
  (gestionnaires, produit vérifié dans la période) ; lien vers le bon papier vierge sur la page publique (déjà public par jeton).

- 01/12/2026 (v0.44 → v0.48 validées) : aucun nouvel accès. Abandon d'impayé, paiement partiel (montant revérifié côté serveur :
  positif, ≤ reste dû) : page d'une commande (gestionnaires). « Remettre à passer » : page compta (trésorier).

- 01/12/2026 (v0.43 validée) : **nouvel accès** `compta.html` (passer en compta), réservé aux administrateurs ayant le droit d'écrire
  en comptabilité (vérifié dans la page). `{{:api}}` écrit en compta avec les droits administrateur : montants recalculés côté serveur,
  signature des totaux, comptes / exercice / projet vérifiés avant l'appel, rien passé deux fois. Côté gestionnaires : un encaissement
  passé en compta n'est plus annulable, une commande qui en a n'est plus supprimable.

- 01/12/2026 (v0.38 et v0.39 validées) : aucun nouvel accès. Encaisser / noter un rendu / annuler un encaissement : page d'une commande
  (gestionnaires, `_gestion.html`) ; montants calculés côté serveur (jamais repris du navigateur), mode vérifié dans la liste des 4 modes.

- 30/11/2026 (v0.37 validée) : **nouvel accès gestionnaires** `modifier.html?id=` (modifier une commande). Droit « gérer » vérifié par
  `_gestion.html` ; id filtré (`intval`), commande et période rechargées côté serveur ; prix, quantités, créneau, règlement revérifiés et total
  recalculé (plancher = coup de pouce, ou prix d'origine s'il était plus bas) ; jeton, numéro, date, source et « payé » inchangés ;
  e-mail seulement à l'adresse de la commande. Côté client : aucun nouvel accès (récapitulatif toujours en lecture seule).

- 30/11/2026 (v0.35 validée) : **nouvelle page publique** `commander.html` (lien permanent pour le site WordPress). Elle ne lit
  aucun paramètre et ne révèle que le jeton d'une période déjà ouverte (= son lien de commande, public par nature). Les périodes
  fermées ou dont la date limite est passée restent invisibles.

- 30/11/2026 (v0.34 validée) : **nouveaux accès** pour les gestionnaires :
  - lien du nom du client vers sa **fiche membre Paheko** (si son e-mail correspond à un membre) — c'est la page de Paheko,
    qui applique ses propres droits : le module ne donne aucun accès en plus ;
  - **e-mail de rappel d'adhésion** (`rappel.html?c=ID`) : tout revérifié côté serveur (droit « gérer », commande existante,
    e-mail = fiche membre, adhésion expirée ou absente aujourd'hui, modèle enregistré) ; envoyé **uniquement à l'adresse de la
    fiche membre** (jamais à une adresse reçue du navigateur) ; aperçu puis envoi (jeton anti-CSRF) ; date et auteur notés
    (`rappel_le`, `rappel_par`). Le modèle (objet, texte) se règle dans Configurer (administrateurs).
  - Noms des PDF : construits côté serveur, nettoyés (`[A-Za-z0-9_.-]`) dans la page PDF ; aucune donnée personnelle.

- 30/11/2026 (v0.31 validée) : aucun changement d'accès. Exemple de décembre retiré du module ; « Compléter les icônes »
  lit les autres périodes du même Paheko (gestionnaires seulement, comme avant). Un import ponctuel de commandes (0.30) a été
  **abandonné à la demande de Norbert** (jugé trop risqué) : il n'existe pas dans le module.

- 30/11/2026 (v0.29 validée) : l'adresse `copie_email` (fiche membre, ex. rouesolidaire@lecrideloeuf.net) reçoit une copie de
  chaque commande en ligne, **avec l'e-mail et le téléphone de la personne** (données déjà visibles des gestionnaires).
  Réglage réservé aux administrateurs (Configurer). PDF de préparation global : réservé aux gestionnaires, comme le PDF par lieu.

- 30/11/2026 (v0.24 validée) : **nouvel accès** — les gestionnaires voient l'état d'adhésion Paheko des clients (par e-mail),
  même sans droit de lecture des membres dans Paheko (état seulement). Choix de l'activité réservé aux administrateurs.
  Ajouts réservés aux gestionnaires : reprendre / retirer un producteur, import tableur. Import JSON déplacé dans Configurer (lien).

- 29/11/2026 (v0.14, en test) : ouverture publique du bon de commande papier vierge par jeton (pas de donnée personnelle) ;
  saisie des commandes papier réservée aux gestionnaires ; PDF de gestion (bons producteurs, préparation par lieu) réservés aux gestionnaires.
- 29/11/2026 : matrice initiale (v0.1, non encore validée).
