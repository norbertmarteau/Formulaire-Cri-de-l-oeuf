{{*
	Corps de l'e-mail récapitulatif (texte brut). Variables reçues : per, numero, prenom, nom, lignes (JSON), total,
	creneau, paiement, lien.
*}}{{:assign lst=$lignes|json_decode}}Bonjour {{$prenom|raw}},

Merci pour votre commande à la Roue solidaire du Cri de l'œuf ({{$per.titre|raw}}).

Commande n° {{$numero}} — {{$prenom|raw}} {{$nom|raw}}

{{#foreach from=$lst item="l"}}- {{$l.qte_txt}} × {{$l.nom|raw}} ({{$l.conditionnement|raw}}){{if $l.precision}} — {{$l.precision|raw}}{{/if}} à {{$l.prix_txt}} € = {{$l.montant_txt}} €
{{/foreach}}
TOTAL : {{$total}} €

Retrait : {{$creneau|raw}}{{if $adh_montant}}
Adhésion au Cri de l'œuf (prix libre) : {{$adh_montant|raw}} €, à régler au retrait, à part de la commande{{/if}}
Règlement au retrait : {{:include file="_paiement.html" mode=$paiement}}

Votre récapitulatif (à imprimer si besoin) :
{{$lien|raw}}

Pour toute modification ou annulation, contactez l'association.

La Roue solidaire — Le Cri de l'œuf
