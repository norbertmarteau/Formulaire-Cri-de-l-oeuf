# Matrice des droits — module « Roue solidaire »

Principe : **refuser par défaut**. Chaque page vérifie elle-même les droits côté serveur.

| Qui | Comment il est reconnu | Ce qu'il peut faire |
|---|---|---|
| **Public** (client, sans compte) | lien `public.html?p=<jeton de la période>` | voir le catalogue de la période **ouverte** et avant la date limite, passer une commande, télécharger le catalogue PDF (`catalogue.html?p=`) et le **bon de commande papier vierge** (`bon_papier.html?p=`, sans aucune donnée personnelle) |
| **Client ayant commandé** | lien `recu.html?c=<jeton de la commande>` (dans l'e-mail et à l'écran) | revoir / imprimer **sa** commande. Pas de modification ni d'annulation en ligne |
| **Membre Paheko sans droit** | connecté, catégorie non cochée | rien : message « réservé aux bénévoles de la Roue solidaire » |
| **Gestionnaire** | connecté + administrateur Paheko (membres ou configuration) **ou** catégorie cochée « Gérer » | périodes, producteurs (reprendre d'une période passée, retirer), produits (dupliquer, réordonner, icônes, import tableur), prix, créneaux, import JSON ; **voir l'état d'adhésion Paheko des clients** (à jour / expirée / sans adhésion / e-mail non trouvé — pas la fiche membre) ; voir toutes les commandes, tableaux de bord, export CSV, PDF bons de commande producteurs et préparation des commandes par lieu ; **saisir une commande papier** (`saisie.html`, même hors délai) ; cocher « payé » ; supprimer une commande |
| **Administrateur Paheko** | `perm_users` ou `perm_config` = 9 | comme gestionnaire + page « Configurer » (catégories, activité d'adhésion, lien vers l'import JSON) |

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
