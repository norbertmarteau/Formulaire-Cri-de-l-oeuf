# Mémoire du projet Formulaire-Cri-de-l-oeuf (à relire en début de séance)

Module Paheko de **commande en ligne à prix libre** pour **La Roue solidaire**, activité de l'association
**Le Cri de l'œuf**. Responsable du projet : Norbert.

Le dépôt contient :
- `modules/roue_solidaire/` — le module, **version 0.52 validée par Norbert le 02/12/2026** (59 fichiers) : c'est le code
  de référence à reprendre. Les versions suivantes sont livrées en .zip et n'arrivent ici qu'une fois validées.
  **Andernach et le Paheko du Cri de l'œuf sont tous les deux en 0.52** (Cri mis à jour par Norbert le 02/12 à 0 h 50).
- `docs/mode_emploi_benevoles_v0.35.pdf` et `docs/comment_commander_clients_v0.35.pdf` (mis à jour le 30/11 au soir) — modes d'emploi avec captures du
  Paheko du Cri de l'œuf (barre du navigateur retirée, noms / e-mails / liens personnels **floutés**, repères numérotés)
- `outils/mode_emploi/` — sources des modes d'emploi (texte `gen.py`, mise en page `commun.css`, captures floutées `img/`,
  `prepare.py` pour recadrer / flouter / numéroter de nouvelles captures) : voir son `LISEZMOI.md`
- `docs/etudes/compta_paheko.md` — **étude** (30/11) des écritures comptables depuis le module, demandée par le trésorier :
  possibilités de l'API, 3 façons de faire, questions au trésorier (rien de codé)
- `INSTALLATION.md` — procédure d'installation sur un nouveau Paheko (4 lots de fichiers)
- `docs/icones_roue_solidaire_v0.24.pdf` — planche des **56 icônes** avec leur nom dans le menu déroulant (et leur code)
- `outils/icones.py` — source des icônes (code → nom du menu, dessin SVG 24×24) ; `outils/gen_icones.py` régénère
  `_icone.html`, `_icones_options.html`, `_icones_palette.html` et la planche PDF :
  `python3 outils/gen_icones.py outils modules/roue_solidaire docs/icones_roue_solidaire_vX.Y.pdf X.Y` (vérifié : reproduit à l'identique)
- `outils/gabarit_produits.py` — fabrique le gabarit d'import (xlsx → converti en .ods avec `soffice --headless --convert-to ods`)
- `donnees/decembre_2026.json` — le catalogue de décembre 2026 mis en données (source : PDF de l'association) ;
  `donnees/catalogue_octobre_2026_extrait.json` (2 producteurs, extrait de PDF) ; `donnees/gabarits/` (gabarit vierge .ods / .csv)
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
  - **prix soutien « et + »** = repère pour donner plus — **pas de plafond** (champ `prix_sol` dans les données).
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
- **Paiement** : la personne **déclare** comment elle réglera : **espèces**, **chèque remis en main propre**,
  **Gentiane papier** ou **Gentiane numérique** (monnaie locale ; valeurs `especes`, `cheque`, `gentiane_papier`,
  `gentiane_numerique`, ancien `gentiane` toléré). Les bénévoles encaissent au retrait et **cochent « payé »** dans la console.
- **Vocabulaire** : « prix coup de pouce » (plancher), « prix producteur », **« prix soutien »** (et non « solidaire » ;
  « Roue solidaire » et « bilan solidarité » restent). On parle de **« préparation des commandes »**, pas de « sacs ».
- **Date limite** de commande par période ; après, la page publique annonce que les commandes sont closes.
- **Stock** : case facultative par produit. Vide = illimité, **rien affiché**. Stock atteint → seulement « épuisé ».
  **Pas de verrou** sur des commandes simultanées : une tolérance sur le stock annoncé est acceptée.
- **Confirmation** : e-mail récapitulatif **et** récapitulatif à l'écran, imprimable, juste après la commande
  (certains e-mails Paheko n'arrivent pas — constaté sur le Paheko de la colo).
- **Console** : périodes, producteurs / catégories (créables), produits, conditionnements, fourchettes de prix,
  lieux et créneaux ; **passer à une nouvelle période** en dupliquant la précédente.
- **Tableaux de bord** : « le plus et le mieux » — par commande, par produit, par producteur (bon de commande),
  par lieu (préparation des commandes), par mode de paiement, et bilan solidarité (montant payé / coût producteur).
- **Commandes papier** : bon de commande vierge à imprimer (`bon_papier.html`, 3 prix + cases quantité / mon prix / total)
  et **saisie par les gestionnaires** (`saisie.html`, même hors délai, e-mail facultatif, marquée « papier » + qui a saisi).
- **Icônes** (plus d'émojis : le moteur PDF ne les dessine pas) : 56 dessins au trait maison (42 + 14 le 30/11 : fruits rouges,
  confitures, légumes, noix/cerneaux/amande ; « Noisettes / amandes » renommé « Noisettes », clé `noix` inchangée), choisis en menu déroulant
  pour chaque producteur et chaque produit ; affichés sur la page de commande, la console et tous les PDF.
- **PDF de gestion** : bons de commande producteurs (1 page par producteur) et préparation des commandes **par lieu**
  (créneaux d'un même lieu regroupés : quantités à apporter + une fiche par commande avec cases à cocher).
- **Catalogue PDF = option C retenue** : une seule saisie (dans la console) ; le module fabrique **lui-même** le
  catalogue PDF à diffuser. Vérifié dans la doc Brindille : `{{:http type="pdf" inline="catalogue.pdf"}}` en
  **première ligne** d'un squelette convertit la page en PDF à la volée (paheko.cloud/modules-brindille-fonctions).
  **Confirmé sur Andernach** (icônes comprises). Style repris du PDF de l'asso : polices Londrina Solid + Open Sans
  (libres, intégrées en base64 dans `_polices.html`), logos tricycle / œuf intégrés, couleurs orange / jaune / vert.
- Remarque : le PDF de décembre 2026 a été produit avec Canva (métadonnées du fichier), Norbert pense que l'asso
  utilise d'ordinaire des outils libres. Sans importance une fois l'option C en place.

## Décisions du 30/11/2026 (v0.16 → v0.24)

- **Produit « en conversion bio »** : case indépendante de BIO et LOCAL (`conversion`).
- **Adhésion « souhaite adhérer »** : adresse, CP, ville et **montant à prix libre** (`adh_*`), noté **à part** (pas dans le total).
- **Vérification des adhésions dans Paheko** (console seulement, **jamais côté client** pour ne pas permettre de tester l'e-mail
  d'un tiers) : e-mail de la commande cherché dans les membres, état **actuel** de l'activité choisie dans « Configurer »
  (`adh_service`) → pastille à jour / expirée / sans adhésion / e-mail non trouvé (≠ pas adhérent), « ⚠ à vérifier » si déclaré à jour.
- **Couleurs** : console aux couleurs du **logo** (orange œuf, jaune d'œuf, anthracite, crème) ; **page client et bon papier
  aux couleurs du catalogue** (Londrina/Open Sans, coup de pouce bleu, producteur orange, soutien jaune doré, BIO vert) —
  choix du 30/11 qui a remplacé l'orange/jaune du logo côté client.
- **Menu de la période** (Produits / Commandes / Période) : onglets + bloc en 4 lignes (Commandes, Lien à diffuser, Documents, Outils).
- **Page de commande** : bandeau crème collant par producteur, une carte blanche par produit, prix producteur en gras ;
  texte d'explication des prix commun (`_texte_prix.html`) ; texte d'accueil : chaque retour à la ligne est gardé.
- **Producteurs** : suggestions en tapant le nom + « Reprendre un producteur d'une période passée » (avec produits et prix) ;
  case **« Retirer »** (supprime ses produits de la période, refusé s'ils ont été commandés ; en duplication : non recopiés).
- **Import tableur** (.ods / .csv lus dans le navigateur, sans IA) dans une période existante ; l'import JSON complet passe
  dans « Configurer › Outil avancé ».
- **Couverture du catalogue** : nouveau logo du Cri de l'œuf (2026) + « Avec le soutien de » et 10 logos, dans l'ordre :
  Halpades, SA Mont-Blanc, DREETS, Mieux Manger Pour Tous, CCAS d'Annecy, CAF 74, Fondation Macif, Fondation Agir sa vie,
  Fonds Germes de la NEF, Agir pour se nourrir.

### Suite du 30/11 (v0.25 → v0.29)
- **PDF de préparation** : fiches (« papillons ») avec case **Préparé** (début de ligne) et **Remis** (fin de ligne), lignes
  numérotées et alternées, « Retrait : lieu — créneau » sous le nom ; **PDF global** de tous les lieux (`preparation.html?tout=1`).
- **E-mail de confirmation** (`_mail_v4.tpl` + `_mail_nettoyage.html`) : titres en majuscules, une ligne vide entre les blocs,
  un produit par ligne, pas de traits ; en bas « UNE QUESTION… Téléphone / E-mail » (réglés dans Configurer :
  `contact_tel`, `contact_email`) ; **copie** de chaque commande en ligne à `copie_email` (ex. rouesolidaire@lecrideloeuf.net),
  **seulement si cette adresse est celle d'une fiche membre** (Paheko : une seule adresse externe par page).
  Adresse de réponse : impossible à choisir (l'expéditeur est l'adresse de l'association dans Paheko) → écrite en clair.

### Décisions de fin de journée (30/11, v0.30 → v0.31)
- **Exemple de décembre (tiré du PDF) retiré** du module : le Cri de l'œuf a ses propres données, modifiées par les bénévoles ;
  on se base sur elles, pas sur Andernach. « Compléter les icônes » reprend les icônes **des autres périodes du même Paheko**.
- **Import des commandes de décembre (formulaire Framasoft) : ABANDONNÉ** par Norbert (« trop risqué », et un outil réutilisable
  pour une opération unique « c'est trop »). Ne pas le reproposer ; pour quelques commandes : « Saisir une commande papier ».
  Les données de l'export Framasoft ont été effacées de l'espace de travail ; elles ne vont jamais dans le dépôt.
- **Mode d'emploi** : deux PDF séparés (bénévoles / clients), à partir des captures de Norbert ; toujours **flouter** noms,
  e-mails, liens `recu.html?c=` (jeton = accès à la commande) et retirer la barre du navigateur avant de diffuser une capture.
- **Modes d'emploi à tenir à jour** à chaque changement visible de la console (sources dans `outils/mode_emploi/`).
- Faire tourner une copie de Paheko dans l'environnement de Claude a été refusé : les captures viennent de Norbert.

### Piste compta (étude du 30/11, en attente des réponses du trésorier)
- Voir `docs/etudes/compta_paheko.md`. Recommandation : **1) récapitulatif comptable par période** (sans écriture),
  puis **2) bouton « Passer en compta » par période** avec prévisualisation et validation par le trésorier (1 écriture de ventes
  multi-lignes par mode de règlement + 1 écriture d'achat par producteur, numéros gardés contre les doublons).
  **Pas** d'écriture par commande. `{{:api}}` = droits admin : contrôle d'accès dans le module, `DROITS.md` à mettre à jour.
- Différence avec Paheko-colo : là-bas la compta n'est pas opérationnelle (mis en attente) ; ici, à confirmer avec le trésorier.

### Version 0.32 → 0.34 (30/11 au soir, validée)
- **Logos du catalogue** : + Fonds de dotation **Biocoop** (11e, en dernier) ; `.couv .partenaires img` en `width/height: auto` +
  `max-height 13mm` / `max-width 38mm` → proportions gardées (Halpades était écrasé).
- **Rappel d'adhésion** : nom du client = lien vers sa fiche membre (`{{$admin_url}}users/details.php?id=`) ; bouton orange
  « ✉ Envoyer un rappel » sous le nom si adhésion expirée / absente → `rappel.html` (aperçu, envoi par `{{:mail}}` à l'adresse
  de la fiche membre, `rappel_le` / `rappel_par`) ; modèle dans Configurer (`rappel_objet`, `rappel_corps`, texte par défaut
  `_rappel_defaut.html`), mots remplacés `{prenom}` `{nom}` `{periode}` `{telephone}` `{email_contact}` ; avertissement s'il reste
  des crochets [ ]. Inclus `_lien_fiche.html`. (Le formulaire de message de Paheko `users/message.php` ne se préremplit pas.)
- **Page de commande sur ordinateur** (> 600 px) : 3 colonnes, cases collées à droite, montant de la ligne sous « Mon prix »
  (`.rs-lt:empty` caché) ; téléphone inchangé.
- **Noms des PDF** : `RS_<période>_<document>_<lieu ou producteur>_<AAAA-MM-JJ_HH-MM>.pdf`, slug fait en SQL dans
  `commandes.html` (accents remplacés, article du lieu retiré, coupé à la virgule), passé en `?f=` et nettoyé par
  `regexp_replace` dans `{{:http … inline=…}}` (fonctionne sur Andernach et ses versions).
- **Texte d'accueil** : un retour à la ligne = `<br />` (marqueur `%%BR%%` posé en SQL puis remplacé après `markdown`), une ligne
  vide = nouveau paragraphe (`p` avec marge), lignes `- ` / `* ` = liste ; plus besoin des lignes « . ».
- Couleurs : le menu, les titres et l'en-tête des tableaux suivent la personnalisation de **chaque** Paheko (Andernach gris/bleu,
  Cri de l'œuf orange/jaune) ; le module ne colore que ses blocs. **Décidé le 30/11 : on ne touche pas aux couleurs** (pas de couleurs de tableaux propres au module ; ne pas le reproposer).

## Encaissements (0.38 → 0.39, validés le 01/12/2026)
- Chaque commande garde ses **mouvements d'argent** ; une modification ne touche jamais un mouvement noté, elle crée un écart
  (état `complement` ou `rendre`), réglé par un nouveau mouvement sur la page de la commande (« Encaisser X € » / « Noter : X € rendus »,
  mode choisi ; « Annuler le dernier encaissement »). États : `non`, `paye`, `complement`, `rendre`.
- Dû = total + adhésion (si « souhaite adhérer ») : l'adhésion est encaissée avec la commande (réponse du trésorier) → part `a`.
- Fragments SQL communs : **`outils/enc_sql_abandon.py`** (à jour, 0.44+ ; s'appuie sur `outils/enc_sql_v043.py`) : EM, EA, DA, ABM, ABA,
  RM, RA, RESTE, ENC, ETAT (en sous-requête), ENTREES (avec reprise des anciens « payé »), AJOUT, DEJA. Le champ `paye` reste tenu à jour (= soldée) pour l'export CSV et le récapitulatif.
- Vue « Règlements et adhésions » : « Encaissé, par caisse », « Reste à encaisser, par mode annoncé », **« Journal des encaissements »**
  (0.39) ; fiches de retrait (vue par lieu, PDF) : « Déjà réglé : 40,00 € espèces le 08/12 ; … — reste 2,00 € » (0.39).
- La compta (0.41) part des mouvements pas encore passés (chaque mouvement passé est marqué).

## Passer en compta (0.41 → 0.43, validée le 01/12/2026 sur Andernach)
- Page `compta.html?periode=` (bouton « Passer en compta (trésorier) » dans la vue « Règlements et adhésions »). Réservée aux
  **administrateurs ET droit d'écriture en comptabilité** (`perm_accounting >= 2`), vérifié dans la page (refus poli sinon).
- **Ventes** : une écriture `ADVANCED` datée du jour (= date de saisie) avec les mouvements **non passés** : débit/crédit net par caisse
  (530 espèces, 5112 chèques, 530GEN Gentiane papier, 512GEN Gentiane numérique), crédit 707 (part commandes) et 756 (part adhésions),
  `id_project` (projet RS) sur les lignes 7. Le formulaire porte une **signature** (nb|Σm|Σa) : si les encaissements ont changé, refus.
  Après succès : chaque mouvement reçoit `compta` (n° d'écriture) et `compta_le`. Vérifiés AVANT l'appel : exercice ouvert à la date,
  comptes présents dans le plan de l'exercice, projet.
- **Achats** : une **dette** (`type="DEBT"`, débit 607 / crédit 401…) par producteur coché, **montant et date de la facture** saisis
  (bon de commande proposé), compte 401 proposé d'après le libellé du compte (= nom du producteur), datalist des 401…, choix retenu dans
  `config.compta.fournisseurs` ; noté dans la période : `compta_achats` = objet `{groupe: {ecriture, montant, date, compte, le, par}}`.
- **Réglages** repliés en bas (codes des comptes + projet) → `config.compta` ; défauts = comptes du trésorier du Cri.
- Garde-fous : mouvement passé = plus annulable (« Annuler le dernier encaissement »), case « payé » grisée dans la liste, commande
  impossible à supprimer ; journal : colonne « Compta » (n° d'écriture ou « à passer »).
- Écritures vérifiées dans le code source de Paheko 1.3.19 (`API.php`, `Transaction::importForm`) : lignes `{account (code), debit, credit,
  label, id_project}`, montants « 12.50 » acceptés, `{{:api}}` renvoie l'écriture (`id`).

## Impayés, paiements partiels, contrôle compta (0.44 → 0.48, validés le 01/12/2026)
- **Impayé — abandonner** (page d'une commande, volet replié sous « Règlement », si reste > 0) : champ `abandon = {m, a, le, par, motif}`
  qui diminue le reste dû sans être de l'argent (aucune écriture) ; état **`impaye`** ; « Annuler l'abandon » (`abandon=null`) ;
  tableau « Impayés abandonnés » dans la vue Règlements ; exclu du « reste à encaisser ».
- **Paiement en plusieurs fois** (0.48) : champ « Montant » (prérempli avec le reste) ; positif, ≤ reste ; réparti d'abord sur la commande
  (`m`) puis l'adhésion (`a`) ; idem en négatif pour un rendu. Étiquette de la liste « reste X € » (ex-« complément »), sous le total (0.46).
- **Écritures supprimées dans Paheko** (0.47, page compta) : mouvements / dettes dont l'écriture n'existe plus dans `acc_transactions` →
  cadre d'alerte + « Remettre à passer » (retire `compta` / `compta_le`, garde seulement les `compta_achats` encore existants).
  Une écriture **modifiée** à la main n'est pas détectée.
- **Créances au 31/12** : le trésorier veut une créance client (réponse du 01/12) ; méthode (contre-passation recommandée), compte
  (411 / 4181) et perte (654) **à confirmer** par lui (message envoyé par Norbert).

## Produits proposés / masqués, bon papier (0.49 → 0.50, validés le 02/12/2026)
- Liste des produits : colonne « À la commande », bouton « ☑ proposé / ☐ masqué » (`form on="basculer"`, bascule `actif`).
- Après un clic (▲▼ ou bascule), la page revient à la même position (sessionStorage + `scrollTo`, plus d'ancre `#p` qui faisait sauter) ;
  après « Enregistrer » un produit : ancre `#p<id>` (ou `#g<groupe>` pour un nouveau produit, id nettoyé avant la redirection).
- Page de commande publique : lien « Télécharger le bon de commande à imprimer (PDF) » sous le catalogue.

## Profils et statistiques (0.51 → 0.52, validés le 02/12/2026)
- Configurer : `config.profils_log` et `config.profils_disp` (listes, un choix par ligne, 30 × 60 car. max, découpées en SQL) ;
  `_profils_listes.html` (keep="listes") rend `$listes.log` / `$listes.disp` (JSON ; « Aucun » toujours en tête du dispositif ; listes de départ tant que non enregistré).
- Commande : champs `profil_log`, `profil_disp` (texte du choix ; vide = non renseigné). Saisis dans la liste « Commandes et paiements »
  (menus `plog[id]` / `pdisp[id]`, enregistrés par le même bouton que les paiements, « Enregistrer les paiements et les profils ») ;
  valeur acceptée = choix de la liste, vide, ou valeur déjà enregistrée ; reproposé d'après la dernière commande de la même adresse e-mail (« repris (n° X) »).
  Jamais dans recap / e-mail / PDF / CSV. Colonne masquée à l'impression.
- `statistiques.html` (`?periode=` et/ou `portee=periode|annee|tout`, `an=`) : année = année de la date limite de la période ;
  camemberts SVG sans bibliothèque (`_camembert.html`, anneaux `stroke-dasharray` sur un cercle de circonférence 100) ; prix choisis par
  commande : total vs Σ qte × prix_prod (± 0,10 €) ; tableaux par profil et (année / tout) par période. Source : `outils/gen_stats.py`.
- Prochaine : **0.53** cagnotte annuelle (année civile ; report N-1 saisi + Σ bilans solidarité ; note sur l'excédent) ; créance au 31/12 (attente du trésorier).

## Modèle de données (module `roue_solidaire`, table `module_data_roue_solidaire`)

- `key="config"` (= `$module.config`) : `cats_gerer` (ids des catégories autorisées à gérer), `adh_service`
  (id de l'activité Paheko qui compte comme adhésion ; 0 = pas de vérification), `contact_tel`, `contact_email`,
  `copie_email` (e-mail de confirmation), `rappel_objet`, `rappel_corps` (modèle du rappel d'adhésion, 0.32).
- `type="periode"` : titre, livraison (texte), date_limite (`AAAA-MM-JJTHH:MM`), ouverte (0/1), jeton (public),
  intro (Markdown), creneaux `[{id, lieu, adresse, quand}]` (un « lieu » = créneaux de même nom de lieu),
  groupes `[{id, nom, lieu, icone}]` (producteurs / catégories, dans l'ordre).
- `type="produit"` : periode_id, groupe (id), ordre, nom, conditionnement, prix_cdp, prix_prod, prix_sol, libelle_prix
  (« prix producteur », « prix productrice », « prix coûtant »…), local, bio, conversion, precision (question « à préciser »,
  ex. « Pomme ou pomme-poire ? » → champ obligatoire côté client), description, stock (vide = illimité), actif,
  icone (clé d'icône : `pomme`, `ble`… ; filtrée `[a-z_]` côté serveur), ordre (réel ; ▲▼ renumérotent 1, 2, 3…).
- `type="commande"` : periode_id, jeton (récap public), numero, nom, prenom, email, tel, adhesion, creneau, paiement,
  lignes `[{produit_id, groupe, nom, conditionnement, precision, qte, prix, montant, prix_prod, qte_txt, prix_txt, montant_txt}]`,
  total, total_txt, commentaire, date, paye (0/1), paye_par, paye_le, rgpd, creneau_txt,
  source (`papier` pour une saisie console, absent = en ligne), saisi_par, rappel_le, rappel_par (0.32), modifie_le, modifie_par,
  modifs `[{le, par, avant, apres}]` (0.37), **encaissements** `[{m, a, mode, le, par, reprise?}]` (0.38 : m = part commande,
  a = part adhésion, négatif = rendu ; `reprise` = « payé » d'avant la 0.38 relu comme un encaissement du total) ; si « souhaite adhérer » : adh_adresse, adh_cp,
  adh_ville, adh_montant, adh_montant_txt.
- Quantité = nombre d'unités du conditionnement (bouteilles, kg, boîtes…) ; décimales acceptées (kg).
  Prix choisi = **prix unitaire** ; montant de la ligne = quantité × prix.

## Pages (v0.35)

Publiques (par jeton, jamais par id) : `commander.html` (**lien permanent** du site WordPress, 0.35 : redirige vers la période ouverte avant
sa date limite — la plus proche s'il y en a plusieurs — sinon « Pas de commande en cours » ; même règle dans l'encadré de `index.html`), `public.html?p=` (commande + panier, script `commande.js`, polices `polices.css`),
`recu.html?c=` (récap imprimable), `catalogue.html?p=` (PDF) / `catalogue_web.html?p=`, `bon_papier.html?p=` (bon vierge PDF).
Gestion (membre connecté + droit « gérer » vérifié dans **chaque** page, via `_gestion.html` ou `_droits.html` pour les PDF/CSV) :
`index.html`, `config.html` (admin : catégories, activité d'adhésion, lien vers l'import JSON), `periode.html` (+ ?copie=),
`produits.html` (▲▼, Dupliquer), `produit.html` (+ ?copie=), `reprendre.html` (reprendre un producteur),
`import_tableur.html` (+ `import_tableur.js`, `gabarit.html` CSV, `gabarit_produits_roue_solidaire.ods`),
`commandes.html` (tableaux de bord ; 0.40 : « Modifier » sous « Voir » dans la liste), `commande.html` (+ bouton « Modifier la commande »), `modifier.html` (0.37 : modifier une commande, préremplie, historique `modifs`, e-mail « modifiée »), `preparation.html` (?cr= un lieu, ?tout=1 tous les lieux), `saisie.html` (commande papier), `export.html` (CSV), `import.html` (JSON),
`completer_icones.html`, `bons_producteurs.html` (PDF), `preparation.html` (PDF par lieu), `rappel.html` (rappel d'adhésion, 0.32).
Inclus : `_style`, `_menu_periode` (onglets + bloc 4 lignes), `_recap`, `_mail_v4.tpl` + `_mail_nettoyage.html` (e-mail), `_paiement`, `_icone` / `_icones*`,
`_polices`, `_logo_oeuf`, `_couverture_logos` (0.36, remplace `_logos_partenaires` : Halpades / Cri / SA Mont-Blanc puis 2 lignes), `_texte_prix`, `_pdf_style`, `_catalogue`, `_verif_adhesion` / `_verif_brut` /
`_pastille_adhesion`, `_lien_fiche` (nom → fiche + bouton rappel), `_rappel_defaut` (modèle par défaut). (L'exemple de décembre `_exemple_decembre_*` a été retiré en 0.31.)

## Règle de livraison (demandée par Norbert le 30/11/2026) — À APPLIQUER À CHAQUE MODIFICATION

- **Toute modification** est livrée dans **un zip de nouvelle version** (`roue_solidaire_vX.Y.zip`, numéro toujours incrémenté)
  contenant les fichiers à installer **et un `LISEZMOI.txt`** : pas à pas d'installation (fichiers nouveaux à déposer,
  fichiers à remplacer puis ré-enregistrer avec une ligne vide, fichiers à supprimer, lots de 15 max, vérification du
  pied de version, puis ce qu'il faut tester).
- **Deux Paheko** : on teste sur **Andernach** (andernach.paheko.cloud, Paheko de travail) ; le module est aussi
  installé sur le **Paheko du Cri de l'œuf** (usage réel). On n'installe sur le Paheko du Cri de l'œuf
  qu'**une fois validé sur Andernach** : préparer alors un **export** = zip cumulatif depuis la version qui y est installée
  avec son propre `LISEZMOI.txt`.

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

### Pièges découverts sur ce projet (29/11/2026)
- **Nom du module** : créé à la main sous « La roue solidaire », il s'appelait `la_roue_solidaire` → table
  `module_data_la_roue_solidaire` introuvable par le code. Le module doit s'appeler exactement `roue_solidaire`.
- **Cache Paheko pire que prévu** : même en **supprimant puis recréant** le module, Paheko a resservi les anciennes versions
  des fichiers de même nom. Seule la « ligne vide + Enregistrer » marche. Astuce : pour un fichier qui doit changer
  absolument, lui donner **un nouveau nom** (ex. `_exemple_decembre_2026_v2.html`, `sacs.html` → `preparation.html`).
  Livrer **uniquement les fichiers modifiés** avec la liste « nouveaux / à ré-enregistrer ».
- **Juste après le 1er `:save`**, relire la table dans la même page échoue (« no such table ») : récupérer le numéro avec
  `assign_new_id="var"` sur un `:save` **sans `key`** (avec `key`, le numéro n'a pas été rendu).
- **Types** : `periode_id` peut se retrouver enregistré en texte → toujours comparer
  `CAST(json_extract(…, '$.periode_id') AS INTEGER) = CAST(:pid AS INTEGER)` et enregistrer `periode_id=$x|intval`.
- `floatval` n'est pas sûr en Brindille : convertir les nombres en SQL (`CAST(replace(:x, ',', '.') AS REAL)`).
- **Champs de saisie** : la CSS de Paheko impose sa largeur aux `input` → `width: 100% !important; min-width: 0 !important`.
  Pas de `type="number"` pour les prix (Chrome perd « 1,2 ») : `type="text" inputmode="decimal"` + conversion virgule.
- **PDF** (`{{:http type="pdf"}}`) : fonctionne sur Paheko.cloud ; les **émojis** n'y sont pas dessinés (losanges) ;
  les SVG en ligne oui (pas de `<use>` vers un sprite) ; donner la couleur du trait en attribut (`stroke="#…"`),
  pas seulement en CSS. Polices et images en data-URI.
- Les `:assign` dans `#foreach` sont perdus aussi (compter avant la boucle).
- Paramètres SQL : un même nom `:x` ne doit pas servir à deux choses dans une page (ex. `:o` ouverte / `:ord` ordre).
- Captures de Norbert (Safari, Mac) : 3378 px de large pour 1960 « affichés » → `outils/mode_emploi/prepare_v035.py` ; les autres tailles dans `prepare.py`.
- Outils de vérification utilisés dans l'environnement de Claude (pas de Paheko local) : contrôle de structure des gabarits,
  exécution de toutes les requêtes `#select` sur une base SQLite d'essai (catalogue de décembre), aperçus PDF avec WeasyPrint.

### Pièges découverts le 30/11/2026
- **Un inclus ne renvoie pas ses variables** sans `keep` : `_gestion.html` calcule `$droits` mais la page qui l'inclut ne le voit pas
  → « Configurer » renvoyait à l'accueil sans rien dire. Faire `{{:include file="_droits.html" keep="droits"}}` dans la page.
- **Le pied « version » d'une page non modifiée ne bouge pas** : Norbert a cru à un problème de cache (accueil resté en « 0.4 »,
  puis aucune page en « 0.23 » quand seul un inclus changeait). Dans le LISEZMOI, dire **quelle page affiche quel numéro**,
  et éviter une version qui ne change aucun pied de page.
- **Un lot de nouveaux fichiers peut disparaître sans message** (vu le 30/11 : les 8 nouveaux fichiers de la 0.21 absents ;
  cause probable : la phrase « si la 0.22 est déjà installée… » en tête du LISEZMOI, ou le fichier .ods). Toujours faire vérifier
  la **liste des fichiers** ; mettre les fichiers inhabituels (.ods) **seuls**, en dernier ; ne pas mettre de raccourci
  « si déjà installé » en tête du LISEZMOI.
- **Activités / cotisations** : la table `services_users` est renommée `services_subscriptions` en Paheko 1.4 → ne pas l'interroger
  en SQL ; utiliser la section documentée `{{#subscriptions user=… id_service=… active=true}}` (fonctionne sur Andernach).
  `SELECT id, label FROM services` et `SELECT … FROM users WHERE email = :e COLLATE NOCASE` fonctionnent.
- **Les `{{:assign}}` dans `#select` / `#foreach` sont perdus** : pour des résultats multiples, écrire des lettres dans une
  capture (`capture="brut"`) puis les classer en SQL (`instr`).
- **Safari** : les `<option>` d'un `<datalist>` doivent avoir un **texte** (sinon lignes blanches).
- **Navigateur intégré de l'application Claude** : Paheko.cloud lui répond « 402 Payment Required » → impossible d'agir à la place
  de Norbert par ce moyen ; seule piste : Chrome + extension Claude (non essayée).
- Fichiers statiques du module (`.js`, `.css`) servis directement (`commande.js` fonctionne) ; mettre `?v=X.Y` dans l'adresse.
- **Lire un tableur sans IA** : le navigateur lit le .ods (zip → `content.xml`, `DecompressionStream('deflate-raw')`) ou le .csv,
  puis envoie une liste JSON que le serveur revérifie entièrement. Excel : enregistrer en .ods ou .csv.

- **E-mails (`{{:mail}}`)** : texte brut seulement (Paheko l'habille d'un en-tête avec les coordonnées de l'association) ;
  **une seule adresse externe par page** (jusqu'à 10 adresses de membres) ; pas de `from` ni d'adresse de réponse ;
  pas d'adresse web autre que celle de l'association dans un message externe (doc « modules-brindille-fonctions »).
- **Un retour à la ligne placé JUSTE APRÈS une balise `{{…}}` est supprimé** (comme le `?>` de PHP) : dans un texte brut
  (e-mail, CSV), terminer ces lignes par une **espace** puis nettoyer (`_mail_nettoyage.html`). Ce n'était PAS Outlook
  (fausse piste de la 0.28).

### Pièges découverts le 30/11 au soir (0.32 → 0.34)
- **Pas de parenthèses dans un `{{if}}`** : `{{if $a && ($b == "x" || $c == "y")}}` → « Error in "if" block: Unexpected '(' ».
  Imbriquer deux `{{if}}`.
- **Pas d'accolades `{ }` dans le SQL d'un `{{#select}}`** : Brindille les prend pour des variables et les transforme en paramètres
  (`'{prenom}'` → `':p0'` → « 14 arguments supplied, but 7 required »). Écrire `char(123) || 'prenom' || char(125)`.
- Ces deux contrôles sont dans `verif.py` (outil de Claude) depuis la 0.34.
- `{{:http type="pdf" inline=…}}` accepte des filtres (`|args:`, `|regexp_replace:`) : c'est ainsi qu'on nomme les PDF.

### Pièges découverts le 01/12/2026 (0.38 → 0.43)
- **Pas de filtre `upper`** en Brindille (« Unknown modifier name: upper ») → `upper()` dans le SQL. Avant d'utiliser un filtre nouveau,
  vérifier qu'il est déjà employé dans une page validée ou dans `Modifiers.php`.
- **Table `acc_years`** : dans Paheko récent, colonne **`status`** (0 = ouvert, 1 = clos, 2 = verrouillé), plus de `closed`
  (lire `migrations/1.3/schema.sql`, pas `1.3.0_schema.sql`).
- **`{{:save}}` fusionne au premier niveau seulement** (`array_merge`) ; `from=` sert à enregistrer plusieurs lignes, pas un objet →
  pour un objet imbriqué, relire le document en SQL, `json_patch`, puis `:save champ=…|json_decode`.
- **Paramètres SQL sans chiffre** (`:ka`, pas `:a1`) : non prouvé que Brindille les accepte, et les outils de contrôle ne les voient pas.
- `$_first` / `$_last` évités : compter avant la boucle.
- **Requêtes trop longues** : la 0.44 (balise `{{#select}}` de 8 777 caractères) a donné « missing closing tag "form" » sur
  `commandes.html` ; raccourcie (≤ 5 700, l'état calculé une fois en sous-requête `(SELECT CASE … FROM (SELECT reste AS r, …))`)
  + imbrication `#select` / `if…else` / `#select` défaite → réglé en 0.45 (cause exacte non prouvée : les deux corrigées).
  Garder chaque balise `{{#select}}` sous ~7 000 caractères.

## Début de séance (« on reprend Formulaire-Cri-de-l-oeuf »)

Récupérer le dépôt, relire `CLAUDE.md`, `DROITS.md`, `A_FAIRE.md` (et `HISTORIQUE.md` si besoin).
Le dépôt `Paheko-colo` sert de référence pour les briques réutilisées (lien public, droits, export, PDF…).

## En fin de séance (« note dans GitHub »)

Mettre à jour `CLAUDE.md`, `DROITS.md`, `HISTORIQUE.md`, `JOURNAL.md`, `A_FAIRE.md` ; puis le sommaire du dépôt `mes-projets`.
