# Matrice des droits — module « Roue solidaire »

Principe : **refuser par défaut**. Chaque page vérifie elle-même les droits côté serveur.

| Qui | Comment il est reconnu | Ce qu'il peut faire |
|---|---|---|
| **Public** (client, sans compte) | lien `public.html?p=<jeton de la période>` | voir le catalogue de la période **ouverte** et avant la date limite, passer une commande, télécharger le catalogue PDF (`catalogue.html?p=`) et le **bon de commande papier vierge** (`bon_papier.html?p=`, sans aucune donnée personnelle) |
| **Client ayant commandé** | lien `recu.html?c=<jeton de la commande>` (dans l'e-mail et à l'écran) | revoir / imprimer **sa** commande. Pas de modification ni d'annulation en ligne |
| **Membre Paheko sans droit** | connecté, catégorie non cochée | rien : message « réservé aux bénévoles de la Roue solidaire » |
| **Gestionnaire** | connecté + administrateur Paheko (membres ou configuration) **ou** catégorie cochée « Gérer » | périodes, producteurs, produits (dupliquer, réordonner, icônes), prix, créneaux, import ; voir toutes les commandes, tableaux de bord, export CSV, PDF bons de commande producteurs et préparation des commandes par lieu ; **saisir une commande papier** (`saisie.html`, même hors délai) ; cocher « payé » ; supprimer une commande |
| **Administrateur Paheko** | `perm_users` ou `perm_config` = 9 | comme gestionnaire + page « Configurer » (choix des catégories) |

Points de vigilance :
- jetons publics = `uuid` (non devinables) ; aucun id de commande dans une URL publique ;
- prix, quantités, produits, créneau, paiement **revérifiés côté serveur** (produit de la bonne période, prix ≥ coup de pouce,
  quantité > 0, créneau existant, mode de paiement de la liste) ; les montants sont recalculés côté serveur ;
- commande refusée si la période est fermée ou la date limite dépassée.

## Historique

- 29/11/2026 (v0.14, en test) : ouverture publique du bon de commande papier vierge par jeton (pas de donnée personnelle) ;
  saisie des commandes papier réservée aux gestionnaires ; PDF de gestion (bons producteurs, préparation par lieu) réservés aux gestionnaires.
- 29/11/2026 : matrice initiale (v0.1, non encore validée).
