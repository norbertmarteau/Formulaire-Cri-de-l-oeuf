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

## Réponses du trésorier (30/11/2026, 23 h, relayées par Norbert) — façon 2 retenue
- Compta tenue dans Paheko : **oui**. Plan comptable associatif (2018, révision 2025) avec quelques modifications. Exercice ouvert : **2026**.
- Comptes : `512A` Compte courant · `512GEN` Compte Gentiane numérique · `530` Caisse · `530GEN` Caisse monnaie locale en Gentianes ·
  `707` Vente de marchandises · `607` Achats de marchandises · `756` Cotisations (adhésions). (Aussi `512B` Livret bleu, `512HA` Hello Asso.)
- Un compte fournisseur par producteur, **créés** : 401APP Aux Plantes Paysannes, 401AS Audrey Suchet, 401BC Biocoop, 401BS Biosicula,
  401DB Didier Bunaz, 401FCP Ferme au champ de la pierre, 401JMA Jardin de Mahila, 401JMU Jardin des Murmures, 401MVP Le Moulin de Vers Pré,
  401NC Les Noyers de Chantesse, 401NM Nathalie Masse - les trésors d'abeille, 401RF Le Rucher des Forges, 401SL Simon Letondal,
  401SV La Savonnerie du Vuache.
- Projet analytique : existe, « La Roue Solidaire », code `RS`.
- Achats : à la **date de la facture**, après réception (le montant de la facture peut différer du bon de commande).
- Paiement des producteurs : virement depuis le compte courant en priorité ; aussi virement Gentiane numérique, parfois espèces,
  Gentiane papier ou chèque.
- Gentiane : caisse et compte **à part, sans conversion** en euros (réutilisées pour une partie des salaires, éventuellement les producteurs).
- Date des écritures : **date de la saisie par le trésorier**.
- Adhésions prises avec les commandes : saisies dans le compte `756` Cotisations.

### Points à éclaircir (30/11)
- Chèques : aucun compte donné (512A directement, ou un compte « chèques à encaisser » à créer ?).
- Date : ventes = date de saisie, achats = date de la facture (à saisir) — à confirmer.
- Adhésions (`adh_montant`) : le module les compte-t-il (ligne 756) ou le trésorier continue-t-il à part ? Sont-elles encaissées avec la commande ?
- Règlement des producteurs : laissé au trésorier dans Paheko (« régler la dette ») — à confirmer.
- Qui peut passer en compta (trésorier seul ? admins ?) ; version du Paheko du Cri de l'œuf (API ≥ 1.3.6).
