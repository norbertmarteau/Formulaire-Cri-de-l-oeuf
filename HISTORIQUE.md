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
