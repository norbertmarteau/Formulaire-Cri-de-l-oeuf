# Étude : écritures comptables depuis le module (30/11/2026)

Demande du trésorier du Cri de l'œuf, relayée par Norbert : que le module saisisse des écritures dans la compta de Paheko.
**Statut : étude seulement, rien de codé.** Réponses du trésorier attendues (questions en bas).

## Possibilités techniques (doc officielle, version 1.3.24)
- `{{:api method="POST" path="accounting/transaction" …}}` depuis Brindille crée une écriture (exemple dans
  paheko.cloud/modules-brindille-fonctions). Types : `EXPENSE`, `REVENUE`, `TRANSFER`, `DEBT`, `CREDIT` (2 lignes : `amount`,
  `debit`, `credit`), `ADVANCED` (`lines` : `account` ou `id_account` + `debit` ou `credit`, `label`, `reference`, `id_project`).
  Champs communs : `id_year`, `label`, `date`, `reference`, `notes` ; options `id_project`, `payment_reference`, `linked_users`…
- Lecture : `accounting/years` (`current` = exercice ouvert), `accounting/charts/{id}/accounts`, journaux, exports.
- **Pas d'endpoint pour lister les projets** (passer par SQL, comme sur Paheko-colo). **Pas de suppression documentée** d'écriture.
- `{{:api}}` local = niveau **admin** par défaut → le module doit lui-même restreindre qui déclenche (trésorier / admins), filtrer
  `$_POST`, recalculer les montants côté serveur ; mettre à jour `DROITS.md` (nouvel accès).
- Les POST avec fichier (import d'écritures) ne marchent pas depuis `{{:api}}`.
- À vérifier : **version du Paheko du Cri de l'œuf** (hébergé sur garradin.eu, « compte d'essai gratuit ») ; Paheko-colo notait ≥ 1.3.6.

## Quoi comptabiliser
1. Ventes encaissées au retrait (espèces, chèques, Gentiane papier, Gentiane numérique) → recettes de ventes de marchandises.
2. Achats aux producteurs (prix producteur, bons de commande ; la facture réelle peut différer).
3. Adhésions : plutôt dans « Activités et cotisations » (déjà gérées par le trésorier ?).
4. Bilan solidarité = ventes − coût producteurs : visible dans les comptes du projet, pas d'écriture spécifique.

## Trois façons de faire
1. **Récapitulatif comptable par période** (page / PDF : encaissé par mode, ventes, dû par producteur, reste à encaisser),
   éventuellement un fichier au format d'import de Paheko que le trésorier importe lui-même. Aucun risque, toute version.
2. **Bouton « Passer en compta » par période** (recommandé) : écran de prévisualisation, ajustable, validation par le trésorier ;
   1 écriture de ventes `ADVANCED` (débit caisse / chèques à encaisser / Gentiane, crédit ventes, projet « Roue solidaire »)
   + 1 écriture d'achat par producteur (préremplie, modifiable) ; numéros d'écriture gardés → pas de doublon ;
   réservé trésorier + admins.
3. Une écriture par commande au moment de « payé » : **déconseillée** (≈ 30 écritures / mois, erreurs de case = écritures
   à annuler à la main, bénévoles écrivant en compta sans le savoir).
Bonus utile : saisir la caisse réellement comptée après une distribution et voir l'écart avec les « payé ».

## Démarche proposée
Façon 1 d'abord (utile tout de suite, valide comptes et montants avec le trésorier), puis façon 2 une fois les réponses
connues ; test sur Andernach avec un exercice d'essai ; `DROITS.md` à jour.

## Questions au trésorier
1. Compta du Cri de l'œuf tenue dans Paheko ? plan comptable ? exercice ouvert ?
2. Comptes : caisse espèces, chèques à encaisser, Gentiane papier, Gentiane numérique, ventes, achats de marchandises,
   fournisseurs (un par producteur ?).
3. Projet analytique « Roue solidaire » ?
4. Achats : à la facture ou d'après le bon de commande ? Paiement des producteurs (chèque, virement, Gentiane) ?
5. Traitement de la Gentiane (caisse à part, conversion) ?
6. Date des écritures : distribution, dépôt en banque, facture ?
7. Adhésions prises avec les commandes : déjà saisies dans « Activités et cotisations » ?
+ version du Paheko du Cri de l'œuf.
