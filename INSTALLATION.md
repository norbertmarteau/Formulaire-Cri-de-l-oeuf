# Installer le module « Roue solidaire » sur un nouveau Paheko

Fichier à utiliser : `roue_solidaire_vX.Y_installation_complete.zip` (contient `modules/roue_solidaire/…`, 39 fichiers).

## 1. Installer le code
**Le module doit s'appeler exactement `roue_solidaire`** (minuscules, tiret bas, sans « la ») : le nom des données
et les liens publics en dépendent.

- **Méthode A — import du zip** : Configuration › Extensions › importer un module depuis le fichier .zip, sans le décompresser.
- **Méthode B — à la main** (si l'import n'est pas possible) : créer un module nommé `roue_solidaire`, décompresser le zip
  sur l'ordinateur, puis dans le code du module « Ajouter » les fichiers **par lots de 15 maximum** (au-delà, les fichiers en trop
  sont ignorés sans message), et vérifier la liste après chaque lot :
  - lot 1 : `_catalogue.html`, `_connexion.html`, `_droits.html`, `_exemple_decembre_2026_v2.html`, `_gestion.html`, `_icone.html`, `_icones.html`, `_icones_options.html`, `_icones_palette.html`, `_icones_select.html`, `_lien.html`, `_logo_oeuf.html`, `_mail.tpl`, `_paiement.html`, `_pdf_style.html`
  - lot 2 : `_polices.html`, `_recap.html`, `_style.html`, `bon_papier.html`, `bons_producteurs.html`, `catalogue.html`, `catalogue_web.html`, `commande.html`, `commandes.html`, `completer_icones.html`, `config.html`, `export.html`, `icon.svg`, `import.html`, `index.html`
  - lot 3 : `module.ini`, `panier.js`, `periode.html`, `preparation.html`, `produit.html`, `produits.html`, `public.html`, `recu.html`, `saisie.html`

Contrôle : la liste du code compte 39 fichiers ; chaque page affiche « version X.Y » en pied.
Sur un Paheko neuf, tous les fichiers sont nouveaux : pas besoin de l'astuce de la « ligne vide ».

## 2. Activer et donner les droits
1. Activer le module (Configuration › Extensions) ; la tuile « Roue solidaire » apparaît.
2. Ouvrir le module › **Configurer** (administrateur) › cocher la ou les catégories de membres qui géreront les commandes.
   Les administrateurs ont toujours tous les droits. Les clients n'ont pas besoin de compte.

## 3. Préparer la première période
- Soit **Importer l'exemple de décembre 2026** (créé *fermé*), puis l'adapter ;
- soit **Nouvelle période** : titre, date limite, texte d'accueil, lieux et créneaux, producteurs (avec icône), puis les produits.
Ensuite, dans « Période » : vérifier la **date limite**, cocher **Commandes ouvertes**.

## 4. Diffuser
- Lien de commande : encadré orange « Lien de commande à diffuser » (bouton « Copier le lien »).
- Catalogue PDF et **bon de commande papier** : liens dans le même encadré.
- Bons papier remplis : Commandes › « Saisir une commande papier ».

## 5. Vérifications conseillées
- Passer une commande test dans une fenêtre de navigation privée (sans être connecté), puis la supprimer.
- Vérifier que l'e-mail récapitulatif arrive (sur certains Paheko.cloud, des e-mails n'arrivent pas).
- Ouvrir le catalogue PDF, un bon de commande producteur et un PDF de préparation par lieu.
