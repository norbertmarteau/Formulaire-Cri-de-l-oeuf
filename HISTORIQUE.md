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
