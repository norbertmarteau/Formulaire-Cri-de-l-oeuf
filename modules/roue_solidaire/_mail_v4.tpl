{{*
	Corps de l'e-mail récapitulatif (texte brut, que Paheko met aussi en page). Variables : per, numero, prenom, nom, lignes (JSON),
	total, creneau, paiement, lien, adh_montant, modifiee (0.37 : commande modifiée par un·e bénévole) ; copie à l'équipe : copie=1, email, tel, source. Contact : « Configurer ».
	ATTENTION (piège Brindille/PHP) : un retour à la ligne placé JUSTE APRÈS une balise {{…}} est supprimé à l'envoi
	(lignes recollées). Chaque ligne de ce fichier se termine donc par une ESPACE ; _mail_nettoyage.html retire ensuite ces espaces
	et les lignes vides en trop. Les balises de contrôle ({{if}}, {{/if}}…) sont placées en début de ligne, jamais seules.
*}}{{if $copie}}COPIE POUR L'ÉQUIPE — commande {{if $source == "papier"}}papier saisie dans la console{{else}}passée en ligne{{/if}} 
Client·e : {{$prenom|raw}} {{$nom|raw}}{{if $email}} · {{$email|raw}}{{/if}}{{if $tel}} · {{$tel|raw}}{{/if}} 
{{else}}Bonjour {{$prenom|raw}}, 
 
{{if $modifiee}}Votre commande à la Roue solidaire a été modifiée. 
Voici le récapitulatif à jour.{{else}}Merci pour votre commande à la Roue solidaire ! 
Voici votre récapitulatif.{{/if}}{{/if}} 
 
COMMANDE N° {{$numero}} — {{$per.titre|raw}} 
{{$prenom|raw}} {{$nom|raw}} 
 
VOS PRODUITS 
{{#select COALESCE((SELECT json_extract(g.value, '$.nom') FROM json_each(:gr) AS g WHERE json_extract(g.value, '$.id') = json_extract(l.value, '$.groupe')), 'Autres produits') AS gnom, ROW_NUMBER() OVER (PARTITION BY json_extract(l.value, '$.groupe') ORDER BY l.key) AS rang, json_extract(l.value, '$.qte_txt') AS q, json_extract(l.value, '$.nom') AS pnom, json_extract(l.value, '$.conditionnement') AS cond, COALESCE(json_extract(l.value, '$.precision'), '') AS prec, json_extract(l.value, '$.prix_txt') AS px, json_extract(l.value, '$.montant_txt') AS mt FROM json_each(:li) AS l ORDER BY COALESCE((SELECT CAST(g.key AS INTEGER) FROM json_each(:gr) AS g WHERE json_extract(g.value, '$.id') = json_extract(l.value, '$.groupe')), 9999), l.key; :li=$lignes :gr=$per.groupes|json_encode}}{{if $rang == 1}} 
 
{{$gnom|raw}}{{/if}} 
• {{$q}} × {{$pnom|raw}} ({{$cond|raw}}){{if $prec}}, {{$prec|raw}}{{/if}} — {{$px}} € l'unité = {{$mt}} €{{/select}} 
 
TOTAL : {{$total}} € 
 
RETRAIT 
{{$creneau|raw}} 
 
RÈGLEMENT AU MOMENT DU RETRAIT 
{{:include file="_paiement.html" mode=$paiement}}{{if $adh_montant}} 
 
ADHÉSION AU CRI DE L'ŒUF 
{{$adh_montant|raw}} € (prix libre), à régler au retrait, à part de la commande{{/if}} 
 
VOTRE RÉCAPITULATIF EN LIGNE (à imprimer si besoin) 
{{$lien|raw}} 
 
UNE QUESTION, UNE MODIFICATION, UNE ANNULATION ?{{if $module.config.contact_tel}} 
Téléphone : {{$module.config.contact_tel|raw}}{{/if}}{{if $module.config.contact_email}} 
E-mail : {{$module.config.contact_email|raw}}{{/if}}{{if !$module.config.contact_tel && !$module.config.contact_email}} 
Contactez l'association.{{/if}} 
 
À bientôt, 
La Roue solidaire — Le Cri de l'œuf 
