logo=open('logo.txt').read()
def fig(nom,leg,cls=''):
    return '<figure class="%s"><img src="img/%s.jpg"/><figcaption>%s</figcaption></figure>'%(cls,nom,leg)
def rep(*items): return '<ol class="reperes">'+''.join('<li>%s</li>'%i for i in items)+'</ol>'
def couv(titre,sous,info):
    return '<section class="couv"><div class="bande"></div><img class="logo" src="%s"/><h1>%s</h1><div class="sous">%s</div><div class="info">%s</div></section>'%(logo,titre,sous,info)
def page(titre,corps,docname):
    return '<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>%s</title><link rel="stylesheet" href="polices.css"><link rel="stylesheet" href="commun.css"><style>h1{string-set:doc "%s"}</style></head><body>%s</body></html>'%(titre,docname,corps)
B=lambda t:'<span class="btn">%s</span>'%t

# ===================== GUIDE DES BÉNÉVOLES =====================
g=couv("Mode d'emploi des bénévoles","La Roue solidaire — commandes en ligne à prix libre",
 "Le Cri de l'œuf · module « Roue solidaire » de Paheko · version 0.31 · décembre 2026")
g+='''
<h2>En bref</h2>
<p>La Roue solidaire fonctionne par <b>périodes de vente</b> (en général une par mois). Pour chaque période, les bénévoles préparent
le catalogue (producteurs, produits, prix, lieux de retrait), puis diffusent un <b>lien public</b>. Les personnes commandent avec ce lien,
<b>sans compte</b> ; elles reçoivent un récapitulatif à l'écran et par e-mail. Les bénévoles suivent les commandes, préparent les colis par lieu,
encaissent au retrait et envoient les bons de commande aux producteurs.</p>
<div class="prix">
<div class="cdp"><b>Prix coup de pouce</b>Le minimum accepté. Il permet l'accès à toutes et tous (environ la moitié du prix producteur).</div>
<div class="prod"><b>Prix producteur</b>Le prix payé par l'association au producteur ou à la productrice : le prix juste.</div>
<div class="sout"><b>Prix soutien « et + »</b>Un repère pour donner plus, sans plafond. Certains donnent plus pour que d'autres puissent donner moins.</div>
</div>
<p>Chaque personne choisit <b>son prix</b> pour chaque produit, à partir du coup de pouce. Le module refuse un prix plus bas, avec un message aimable.</p>
<div class="encadre vert"><b class="titre">Qui peut utiliser la console ?</b>
Il faut un <b>compte Paheko</b> dans une catégorie de membres autorisée (voir « Réglages », dernière partie). Les personnes qui commandent, elles, n'ont pas besoin de compte.</div>

<h3>Sommaire</h3>
<div class="sommaire">
<p>1. Le déroulé d'une période</p><p>2. Ouvrir le module</p><p>3. Préparer la période</p><p>4. Les produits</p>
<p>5. Diffuser le lien et les documents</p><p>6. Suivre les commandes et les paiements</p><p>7. Saisir une commande papier</p>
<p>8. Préparer les commandes et le jour du retrait</p><p>9. Les bons de commande producteurs</p><p>10. Passer à la période suivante</p>
<p>11. Réglages (administrateurs)</p><p>12. Questions fréquentes</p></div>

<h2 class="saut">1. Le déroulé d'une période</h2>
<table class="cycle">
<tr><td class="n">1</td><td class="q">Préparer</td><td>Créer la période (ou dupliquer la précédente), vérifier producteurs, produits, prix, lieux et créneaux, et la date limite.</td></tr>
<tr><td class="n">2</td><td class="q">Ouvrir</td><td>Cocher « Commandes ouvertes ». Le lien public fonctionne jusqu'à la date limite.</td></tr>
<tr><td class="n">3</td><td class="q">Diffuser</td><td>« Copier le lien de commande » et l'envoyer (mail, site, réseaux) avec le catalogue PDF. Imprimer quelques bons papier.</td></tr>
<tr><td class="n">4</td><td class="q">Suivre</td><td>Regarder les commandes arriver ; saisir les bons papier reçus.</td></tr>
<tr><td class="n">5</td><td class="q">Commander aux producteurs</td><td>Après la date limite, imprimer ou envoyer les bons de commande producteurs (une page par producteur).</td></tr>
<tr><td class="n">6</td><td class="q">Préparer les commandes</td><td>Imprimer le PDF de préparation de chaque lieu : quantités à apporter, puis une fiche par commande.</td></tr>
<tr><td class="n">7</td><td class="q">Retrait et paiement</td><td>Remettre les commandes, encaisser, cocher « payé » dans la console.</td></tr>
<tr><td class="n">8</td><td class="q">Mois suivant</td><td>« Dupliquer » la période : tout est recopié, il ne reste qu'à ajuster.</td></tr>
</table>

<h2>2. Ouvrir le module</h2>
<p>Connectez-vous à Paheko, puis cliquez sur la tuile <b>Roue solidaire</b> (ou sur « Roue solidaire » dans le menu de gauche).</p>
'''+fig('b01_accueil_paheko',"L'accueil de Paheko : la tuile « Roue solidaire » (repère 1).",'moyen')+'''
<p>La page d'accueil du module liste les <b>périodes de vente</b>, avec leur date limite, leur état et le nombre de commandes.</p>
'''+fig('b02_accueil_module',"La liste des périodes.")+rep(
 B('Nouvelle période')+" : créer une période vide.",
 B('Configurer')+" : réglages (administrateurs seulement).",
 B('Copier le lien de commande')+" : le lien public à diffuser est copié ; il suffit de le coller dans un mail ou un message.",
 B('Commandes')+" : la liste des commandes et les tableaux de bord.",
 B('Produits')+" : la liste des produits de la période.",
 B('Période')+" : titre, date limite, ouverture, lieux, producteurs.",
 B('Catalogue PDF')+" : le catalogue à diffuser, fabriqué automatiquement.",
 B('Dupliquer')+" : créer la période suivante à partir de celle-ci.")+'''

<h2 class="saut">3. Préparer la période</h2>
<p>Onglet <b>« Période, lieux et producteurs »</b>. En haut de chaque page de la période, un bloc rappelle l'état des commandes
et donne les liens utiles : <b>Commandes</b> (ouvertes ou closes), <b>Lien à diffuser</b>, <b>Documents</b> et <b>Outils</b>.</p>
'''+fig('b03_periode_haut',"Le haut de la page Période.")+rep(
 "<b>Commandes ouvertes</b> : tant que la case n'est pas cochée, le lien public ne permet pas de commander. Après la <b>date limite</b>, les commandes se ferment toutes seules.",
 "<b>Texte d'accueil</b> : affiché en haut de la page de commande et dans le catalogue PDF. Chaque retour à la ligne est gardé ; **mot** s'écrit en gras.",
 "<b>Lieux et créneaux</b> : une ligne par créneau (lieu, adresse, jour et heure). Les créneaux d'un même lieu sont regroupés pour la préparation. Pour retirer un créneau, videz le lieu ; « + Ajouter une ligne » pour en ajouter.")+fig('b04_periode_producteurs',"Le bas de la page Période : les producteurs.")+rep(
 "<b>Icône</b> : un petit dessin affiché devant le nom (page de commande, console, PDF).",
 "<b>Retirer</b> : le producteur disparaît de la période avec ses produits. Impossible si l'un de ses produits a déjà été commandé.",
 "<b>Nouveau producteur ou catégorie</b> : en tapant le nom, les producteurs déjà connus sont proposés (lieu et icône remplis tout seuls).",
 "<b>Reprendre un producteur d'une période passée</b>, avec ses produits et ses prix.",
 "N'oubliez pas <b>Enregistrer la période</b>.")+'''
<div class="encadre"><b class="titre">Bon à savoir</b>
L'ordre des producteurs (colonne « Ordre ») est l'ordre d'affichage sur la page de commande et dans le catalogue. Un « producteur »
peut aussi être une catégorie (par exemple « Produits d'hygiène »).</div>

<h2 class="saut">4. Les produits</h2>
<p>Onglet <b>Produits</b> : les produits rangés par producteur, avec les trois prix, le stock et le nombre déjà commandé.</p>
'''+fig('b06_produits',"La liste des produits.")+rep(
 "Les onglets de la période : Produits, Commandes, Période.",
 "<b>Lien à diffuser</b> : copier le lien ou ouvrir la page de commande, pour vérifier.",
 "<b>Documents</b> : catalogue PDF, catalogue en page web, bon de commande papier.",
 "<b>Outils</b> : reprendre un producteur, importer des produits depuis un tableur, compléter les icônes manquantes.",
 "<b>▲ ▼</b> : monter ou descendre le produit dans la liste.",
 "<b>Modifier</b> : ouvrir la fiche du produit.",
 "<b>Dupliquer</b> : créer un produit semblable (autre conditionnement, autre variété…).",
 "<b>Ajouter un produit ici</b> : nouveau produit chez ce producteur.")+'''
<h3>La fiche d'un produit</h3>
'''+fig('b07_produit',"La fiche d'un produit.")+rep(
 "<b>Prix coup de pouce</b> : le minimum accepté à la commande.",
 "<b>Calculer les deux autres</b> : à partir du prix producteur, propose le coup de pouce (50 %) et le prix soutien (+ 10 %). On peut ensuite les modifier.",
 "<b>Question « à préciser »</b> (facultatif), par exemple « Quelle variété ? » : la personne devra y répondre pour commander ce produit.",
 "<b>Stock</b> : laisser vide = illimité (rien n'est affiché). Quand le stock est atteint, le produit apparaît « épuisé ».",
 "<b>Proposé à la commande</b> : décocher pour masquer un produit sans le supprimer.")+'''
<p>Le <b>conditionnement</b> est l'unité commandée : si le conditionnement est « 1 kg », une quantité de 3 veut dire 3 kg.
Les cases <b>LOCAL</b>, <b>BIO</b> et <b>EN CONVERSION BIO</b> affichent une étiquette. Un produit déjà commandé ne peut pas être supprimé : décochez « Proposé à la commande ».</p>

<h3>Reprendre un producteur d'une période passée</h3>
<p>Le producteur choisi est ajouté <b>avec ses produits et ses prix</b> de la dernière période où il apparaissait. Vérifiez ensuite les prix.</p>
'''+fig('b08_reprendre',"« Reprendre un producteur » : choisir dans la liste puis cliquer sur le bouton (1). Ici, la liste est vide car il n'y a encore qu'une période.")+'''
<h3>Importer des produits depuis un tableur</h3>
'''+fig('b09_import_tableur',"Importer des produits (tableur).")+rep(
 "Télécharger le <b>gabarit</b> (.ods pour LibreOffice, ou .csv) et le remplir : une ligne par produit et par conditionnement. Avec Excel, enregistrer au format .ods ou .csv.",
 "Choisir le fichier rempli : le module affiche ce qui va être ajouté.",
 "<b>Ajouter ces produits à la période</b> : rien n'est supprimé, les produits sont ajoutés.")+'''

<h2 class="saut">5. Diffuser le lien et les documents</h2>
<p>Dans le bloc en haut des pages de la période :</p>
<ul>
<li><b>Copier le lien de commande</b> : à coller dans un mail, sur le site ou les réseaux. Le lien reste le même pendant toute la période.</li>
<li><b>Catalogue (PDF)</b> : le catalogue mis en page aux couleurs de l'association, avec les logos des partenaires. Il se met à jour tout seul quand on modifie un produit.</li>
<li><b>Bon de commande papier (PDF)</b> : à imprimer pour les personnes qui ne commandent pas en ligne.</li>
</ul>
'''+fig('c08_bon_papier',"Le bon de commande papier (début de la première page).",'moyen')+'''

<h2 class="saut">6. Suivre les commandes et les paiements</h2>
<p>Onglet <b>Commandes</b>. En haut, les chiffres clés ; en dessous, plusieurs vues.</p>
'''+fig('b10_commandes',"La vue « Commandes et paiements ». Les noms sont floutés dans ce mode d'emploi.")+rep(
 "<b>Les chiffres clés</b> : nombre de commandes, total commandé, déjà encaissé, reste à encaisser, coût producteurs et bilan solidarité (total payé moins coût producteurs).",
 "<b>Les vues</b> : Commandes et paiements, Par produit, Par producteur, Par lieu (préparation), Règlements et adhésions, Imprimer.",
 "<b>Payé</b> : cocher la case quand la commande est réglée…",
 "… puis cliquer sur <b>Enregistrer les paiements cochés</b>.")+'''
<p>La colonne <b>Adhésion</b> montre ce que la personne a déclaré et, en dessous, ce qu'en dit Paheko aujourd'hui (pastille « Paheko : à jour »).
Une commande saisie à partir d'un bon papier porte l'étiquette <b>papier</b>. Le bouton <b>Voir</b> ouvre la commande.</p>
<h3>Une commande</h3>
'''+fig('b11_commande',"Le détail d'une commande.")+rep(
 "<b>Marquer comme payée</b> (ou « Annuler le paiement »).",
 "<b>Le récapitulatif vu par le client</b> : à lui renvoyer si l'e-mail n'est pas arrivé.",
 "<b>Supprimer</b> : cocher la confirmation puis cliquer. La suppression est définitive.")+'''
<h3>Règlements et adhésions</h3>
'''+fig('b15_reglements',"La vue « Règlements et adhésions ».")+'''
<p>En haut : les totaux par mode de règlement (espèces, chèque, Gentiane papier ou numérique), encaissés ou non.
En bas : les adhésions déclarées et l'état dans Paheko (recherche par l'adresse e-mail de la commande).</p>
<div class="encadre"><b class="titre">Comment lire les pastilles d'adhésion</b>
« ⚠ à vérifier » : la personne s'est déclarée à jour mais Paheko ne trouve pas d'adhésion à jour.<br/>
« E-mail non trouvé » ne veut pas dire « pas adhérent·e » : la personne a peut-être une autre adresse dans Paheko.<br/>
Ces informations restent dans la console : la personne qui commande ne les voit jamais.</div>

<h2 class="saut">7. Saisir une commande papier</h2>
<p>Bloc du haut › Outils › <b>+ Saisir une commande papier</b>. On recopie le bon papier : coordonnées, adhésion, lieu de retrait, puis quantité
et prix pour chaque produit. Les prix sont contrôlés comme en ligne (pas en dessous du coup de pouce). La saisie reste possible
<b>après la date limite</b>, l'e-mail est facultatif, et la commande est marquée « papier » avec le nom de la personne qui l'a saisie.</p>
'''+fig('b16_saisie',"La saisie d'une commande papier.")+rep(
 "<b>Bon de commande papier (PDF)</b> : le bon vierge à imprimer.",
 "<b>Enregistrer la commande papier</b>, en bas : le panier et le total se mettent à jour pendant la saisie.")+'''

<h2 class="saut">8. Préparer les commandes et le jour du retrait</h2>
<p>Commandes › vue <b>Par lieu (préparation)</b> : les commandes sont regroupées par lieu de retrait, créneau par créneau.</p>
'''+fig('b12_par_lieu',"La vue « Par lieu (préparation) ».")+rep(
 "<b>PDF : préparation de tous les lieux</b> : tout imprimer d'un coup.",
 "<b>PDF de ce lieu</b> : seulement le lieu choisi.")+'''
<p>Le PDF d'un lieu commence par les <b>quantités totales à apporter</b> sur ce lieu, puis donne <b>une fiche par commande</b>
(nom, montant, mode de règlement, « payé » ou « à encaisser », lieu et créneau de retrait).</p>
'''+fig('b13_pdf_preparation',"Les fiches de préparation (PDF).",'moyen')+rep(
 "<b>Préparé</b> : cocher au moment de préparer le colis.",
 "<b>Remis</b> : cocher quand le produit est remis à la personne.")+'''
<div class="encadre vert"><b class="titre">Le jour du retrait</b>
Remettre la commande, encaisser selon le mode annoncé (espèces, chèque en main propre, Gentiane papier ou numérique), puis cocher
« payé » dans la console (vue « Commandes et paiements », ou « Marquer comme payée » dans la commande). L'étiquette « à encaisser »
de la fiche aide à repérer ce qui n'est pas encore réglé.</div>

<h2>9. Les bons de commande producteurs</h2>
<p>Commandes › vue <b>Par producteur</b> › <b>PDF : bons de commande</b> : une page par producteur, avec les quantités totales
et les montants <b>au prix producteur</b>.</p>
'''+fig('b14_bon_producteur',"Un bon de commande producteur.",'moyen')+'''

<h2 class="saut">10. Passer à la période suivante</h2>
<p>Sur l'accueil du module, bouton <b>Dupliquer</b> de la période qui se termine. Une page « Nouvelle période (copie de …) » s'ouvre,
déjà remplie avec les lieux, les créneaux et les producteurs. <b>Rien n'est créé tant qu'on n'a pas cliqué sur « Enregistrer la période »</b>.</p>
'''+fig('b18_dupliquer',"La page qui s'ouvre après « Dupliquer ».")+rep(
 "<b>Titre</b> : remplacer « … (copie) » par le nom du mois.",
 "<b>Date limite</b> : elle est <b>vide</b> (la date grisée n'est qu'un exemple) ; il faut la saisir. Corriger aussi le sous-titre (date de livraison).",
 "<b>Commandes ouvertes</b> : décochée. La laisser ainsi tant que la période n'est pas prête.",
 "<b>Recopier aussi les produits et leurs prix</b> : cochée, tous les produits de la période précédente sont recopiés.",
 "<b>Créneaux</b> : changer les jours et les heures ; vider un lieu pour retirer un créneau.",
 "<b>Retirer</b> : cocher pour un producteur absent ce mois-ci (ses produits ne sont pas recopiés).")+'''
<p>Enregistrez, puis vérifiez les prix et le stock dans l'onglet <b>Produits</b>. Quand tout est prêt : revenez dans « Période »,
cochez « Commandes ouvertes », enregistrez, puis diffusez le <b>nouveau</b> lien.</p>
<div class="encadre"><b class="titre">Attention</b>
Chaque période a son propre lien. Le lien du mois précédent ne permet plus de commander une fois sa date limite passée.</div>

<h2>11. Réglages (administrateurs)</h2>
<p>Accueil du module › <b>Configurer</b>. Cette page est réservée aux administrateurs de Paheko.</p>
'''+fig('b17_config',"La page de configuration.")+rep(
 "<b>Qui peut gérer</b> : cocher les catégories de membres autorisées à utiliser la console. Les administrateurs de Paheko ont toujours tous les droits.",
 "<b>Activité d'adhésion</b> : l'activité Paheko qui compte comme adhésion (ex. « Adhésion annuelle ») ; elle sert aux pastilles d'adhésion.",
 "<b>E-mail de confirmation</b> : téléphone et e-mail de contact écrits en bas du message, et l'adresse qui reçoit une copie de chaque commande. Cette adresse doit être celle d'une <b>fiche membre</b> de Paheko, sinon la copie n'est pas envoyée (le cadre vert le confirme).")+'''

<h2 class="saut">12. Questions fréquentes</h2>
<div class="encadre"><b class="titre">« Je n'ai pas reçu l'e-mail de confirmation »</b>
Certains e-mails n'arrivent pas, ou arrivent dans les indésirables. Ouvrez la commande dans la console et envoyez à la personne le lien
« Récapitulatif vu par le client » : elle y retrouve sa commande et peut l'imprimer.</div>
<div class="encadre"><b class="titre">« Je me suis trompé·e dans ma commande »</b>
Une commande ne se modifie pas. Supprimez-la (case de confirmation puis « Supprimer ») et ressaisissez-la avec « Saisir une commande papier ».</div>
<div class="encadre"><b class="titre">« Le site me dit que mon prix est trop bas »</b>
C'est voulu : on ne peut pas payer moins que le prix coup de pouce. Le message indique le minimum pour chaque produit concerné.</div>
<div class="encadre"><b class="titre">Un produit n'est plus disponible</b>
Indiquez un stock (le produit apparaîtra « épuisé » une fois le stock atteint) ou décochez « Proposé à la commande ».
Un produit déjà commandé ne peut pas être supprimé.</div>
<div class="encadre"><b class="titre">Les commandes sont closes alors qu'il reste du temps</b>
Vérifiez dans « Période » que la case « Commandes ouvertes » est cochée et que la date limite est la bonne.</div>
<div class="encadre"><b class="titre">Une icône manque</b>
Choisissez-la dans la fiche du produit ou du producteur, ou utilisez « Compléter les icônes manquantes » (Outils) : le module reprend
les icônes des produits et producteurs de même nom des périodes précédentes.</div>
<div class="encadre rouge"><b class="titre">Données personnelles</b>
Les noms, e-mails et téléphones des personnes qui commandent ne servent qu'à gérer les commandes. Ne les copiez pas ailleurs
et ne diffusez pas les exports ou les PDF de préparation en dehors de l'équipe.</div>
'''
open('guide_benevoles.html','w').write(page("Mode d'emploi des bénévoles — La Roue solidaire",g,"Mode d'emploi des bénévoles"))

# ===================== FICHE CLIENTS =====================
c=couv("Comment commander ?","La Roue solidaire — commande en ligne à prix libre","Le Cri de l'œuf · achats groupés de produits locaux")
c+='''
<h2>Le principe</h2>
<p>La Roue solidaire, ce sont des <b>achats groupés</b> de produits locaux, organisés par l'association Le Cri de l'œuf.
Pour participer, il faut <b>adhérer</b> à l'association. Il n'y a pas besoin de compte : on commande avec le <b>lien</b> diffusé par l'association
(ou avec un bon papier).</p>
<p>Pour chaque produit, <b>vous choisissez votre prix</b>, entre trois repères :</p>
<div class="prix">
<div class="cdp"><b>Prix coup de pouce</b>Le minimum, qui permet l'accès à toutes et tous.</div>
<div class="prod"><b>Prix producteur</b>Le prix payé par l'association au producteur ou à la productrice.</div>
<div class="sout"><b>Prix soutien « et + »</b>Pour celles et ceux qui souhaitent donner un peu plus.</div>
</div>
<p>Certains donnent plus pour que d'autres puissent donner moins : c'est ce qui permet à tout le monde d'avoir accès à une alimentation choisie,
et aux producteurs d'être justement rémunérés.</p>

<h2>1. Ouvrir la page de commande</h2>
'''+fig('c01_haut',"Le haut de la page de commande.",'moyen')+rep(
 "La <b>date limite</b> de commande, et le catalogue à télécharger.",
 "Vos <b>coordonnées</b> : nom, prénom et e-mail sont obligatoires (le récapitulatif vous est envoyé par e-mail).",
 "Votre <b>adhésion</b> : à jour, pas sûr·e, ou pas encore adhérent·e. Si vous souhaitez adhérer, on vous demande votre adresse et le montant de votre adhésion (à prix libre, réglé à part).")+'''
<p>Choisissez ensuite le <b>lieu et le créneau</b> où vous récupérerez votre commande.</p>

<h2 class="saut">2. Choisir vos produits</h2>
'''+fig('c02_produits',"Les produits, rangés par producteur.",'moyen')+rep(
 "<b>Quantité</b> : le nombre de bouteilles, de kilos, de boîtes… selon le conditionnement indiqué en dessous (ex. « × 1 kg »).",
 "<b>Votre prix</b> par unité : à partir du prix coup de pouce. Rien n'est proposé d'avance : c'est vous qui choisissez.",
 "Le montant de la ligne se calcule tout seul.",
 "<b>Votre panier</b>, en bas de l'écran : le total se met à jour au fur et à mesure. « détail » montre la liste.")+'''
<p>Si un produit pose une question (par exemple une variété), répondez dans la case prévue. Un produit marqué « épuisé » ne peut plus être commandé.</p>
'''+fig('c03_erreur',"Un prix sous le coup de pouce : la case devient rose (1) et un message indique le minimum (2).",'moyen')+'''

<h3 style="page-break-before: always">Sur un téléphone</h3>
<p>La page s'adapte à l'écran du téléphone : le nom du producteur reste affiché en haut pendant que vous faites défiler ses produits,
et le panier avec le total et le bouton « Valider ma commande » reste toujours visible en bas de l'écran.</p>
'''+fig('c05_iphone',"La page de commande sur un iPhone : les produits (à gauche) et le bas de la page (à droite).",'iphone')+'''
<h2 class="saut">3. Règlement et validation</h2>
'''+fig('c04_reglement',"Le bas de la page.",'moyen')+rep(
 "Indiquez comment vous <b>réglerez au moment du retrait</b> : espèces, chèque remis en main propre, Gentiane papier ou Gentiane numérique.",
 "Acceptez l'utilisation de vos coordonnées (seulement pour gérer la commande).",
 "Écrivez en chiffres le nombre demandé (pour vérifier que vous êtes humain).",
 "Cliquez sur <b>Valider ma commande</b>.")+'''
<p>Le paiement se fait <b>au moment du retrait</b>, pas en ligne.</p>

<h2>4. Votre récapitulatif</h2>
'''+fig('c06_recu',"Le récapitulatif affiché juste après la commande. « Imprimer » (1) pour le garder sur papier.",'moyen')+'''
<p>Vous recevez aussi un <b>e-mail récapitulatif</b> (pensez à regarder dans les indésirables). Il contient un lien vers votre récapitulatif en ligne,
et les coordonnées de l'association.</p>
'''+fig('c07_email',"L'e-mail de confirmation (ici sur un téléphone ; le nom et le lien personnel sont floutés).",'moyen')+'''
<div class="encadre"><b class="titre">Une question, une modification, une annulation ?</b>
Contactez l'association avec le téléphone ou l'e-mail indiqués en bas de l'e-mail de confirmation.</div>
<div class="encadre vert"><b class="titre">Pas d'ordinateur ni de téléphone ?</b>
Demandez un <b>bon de commande papier</b> à l'association : on y retrouve les mêmes informations et les mêmes prix. Remplissez-le et rendez-le avant la date limite.</div>
'''
open('fiche_clients.html','w').write(page("Comment commander — La Roue solidaire",c,"Comment commander"))
