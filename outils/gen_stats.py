import sys
D=sys.argv[1]
ORD="""(SELECT d.id,
	COALESCE(json_extract(d.document, '$.profil_log'), '') AS lg,
	COALESCE(json_extract(d.document, '$.profil_disp'), '') AS dp,
	CAST(json_extract(d.document, '$.total') AS REAL) AS tot,
	CAST(json_extract(d.document, '$.periode_id') AS INTEGER) AS pid,
	(SELECT TOTAL(CAST(json_extract(l.value, '$.qte') AS REAL) * CAST(json_extract(l.value, '$.prix_prod') AS REAL)) FROM json_each(d.document, '$.lignes') AS l) AS cout
	FROM module_data_roue_solidaire AS d
	WHERE json_extract(d.document, '$.type') = 'commande' AND (
		(:portee = 'periode' AND CAST(json_extract(d.document, '$.periode_id') AS INTEGER) = CAST(:pid AS INTEGER))
		OR (:portee = 'annee' AND EXISTS (SELECT 1 FROM module_data_roue_solidaire AS pp WHERE pp.id = CAST(json_extract(d.document, '$.periode_id') AS INTEGER) AND json_extract(pp.document, '$.type') = 'periode' AND substr(json_extract(pp.document, '$.date_limite'), 1, 4) = CAST(:an AS TEXT)))
		OR (:portee = 'tout' AND EXISTS (SELECT 1 FROM module_data_roue_solidaire AS pp WHERE pp.id = CAST(json_extract(d.document, '$.periode_id') AS INTEGER) AND json_extract(pp.document, '$.type') = 'periode'))))"""
CAT="CASE WHEN o.cout <= 0.004 THEN 0 WHEN o.tot < o.cout - 0.1 THEN 1 WHEN o.tot > o.cout + 0.1 THEN 3 ELSE 2 END"
def parts(champ, liste, nr):
    return f"""{{{{#select json_group_array(json_object('lib', z.lib, 'n', z.n, 'nr', z.nr)) AS j FROM (
		SELECT l.value AS lib, (SELECT COUNT(*) FROM {ORD} AS o WHERE o.{champ} = l.value) AS n, 0 AS nr, l.key AS k FROM json_each(:{liste}) AS l
		UNION ALL SELECT o.{champ} AS lib, COUNT(*) AS n, 0 AS nr, 1000 AS k FROM {ORD} AS o
			WHERE o.{champ} != '' AND NOT EXISTS (SELECT 1 FROM json_each(:{liste}) WHERE value = o.{champ}) GROUP BY o.{champ}
		UNION ALL SELECT '{nr}' AS lib, (SELECT COUNT(*) FROM {ORD} AS o WHERE o.{champ} = '') AS n, 1 AS nr, 2000 AS k
		ORDER BY k, lib) AS z;
	:pid=$pid :portee=$portee :an=$an :{liste}=$listes.{'log' if champ=='lg' else 'disp'}}}}}"""
def tableau(champ, liste, titre):
    return f"""	<table class="list" style="max-width: 60em;">
		<thead><tr><th>{titre}</th><th class="rs-num">Commandes</th><th class="rs-num">Total commandé</th><th class="rs-num">Coût producteurs</th>
			<th class="rs-num">Bilan solidarité</th><th class="rs-num">Payées en dessous du prix producteur</th></tr></thead>
		<tbody>
		{{{{#select CASE WHEN o.{champ} = '' THEN 'Non renseigné' ELSE o.{champ} END AS lib, COUNT(*) AS n,
			replace(printf('%.2f', TOTAL(o.tot)), '.', ',') AS tot, replace(printf('%.2f', TOTAL(o.cout)), '.', ',') AS cout,
			replace(printf('%+.2f', TOTAL(o.tot) - TOTAL(o.cout)), '.', ',') AS bilan,
			SUM({CAT} = 1) AS sous
			FROM {ORD} AS o GROUP BY o.{champ}
			ORDER BY o.{champ} = '', COALESCE((SELECT key FROM json_each(:{liste}) WHERE value = o.{champ}), 1000), o.{champ};
			:pid=$pid :portee=$portee :an=$an :{liste}=$listes.{'log' if champ=='lg' else 'disp'}}}}}
			<tr><th>{{{{$lib}}}}</th><td class="rs-num">{{{{$n}}}}</td><td class="rs-num">{{{{$tot}}}} €</td><td class="rs-num">{{{{$cout}}}} €</td>
				<td class="rs-num">{{{{$bilan}}}} €</td><td class="rs-num">{{{{$sous}}}}</td></tr>
		{{{{/select}}}}
		</tbody>
	</table>"""
page=f"""{{{{:include file="_gestion.html"}}}}
{{{{*
	0.51 — Statistiques d'une période, d'une année ou de toutes les périodes, pour les partenaires : profils des commandes (notés par les bénévoles dans la liste des commandes)
	et prix choisis. On compte des COMMANDES (pas des personnes). Aucun nom, aucune coordonnée sur cette page.
	Réservé aux gestionnaires (_gestion.html).
*}}}}
{{{{:assign per=null}}}}
{{{{if $_GET.periode}}}}{{{{#load type="periode" id=$_GET.periode|intval}}}}{{{{:assign .="per"}}}}{{{{/load}}}}{{{{/if}}}}
{{{{* Portée : une période, une année (année de la date limite de commande) ou toutes les périodes. Valeurs filtrées. *}}}}
{{{{:assign portee=$_GET.portee}}}}
{{{{if $portee != "annee" && $portee != "tout"}}}}{{{{if $per}}}}{{{{:assign portee="periode"}}}}{{{{else}}}}{{{{:assign portee="tout"}}}}{{{{/if}}}}{{{{/if}}}}
{{{{:assign an=$_GET.an|intval}}}}
{{{{if $portee == "annee" && !$an}}}}{{{{:assign portee="tout"}}}}{{{{/if}}}}
{{{{:assign pid=$per.id|intval}}}}
{{{{:include file="_profils_listes.html" keep="listes"}}}}
{{{{:assign retour="?"}}}}{{{{if $per}}}}{{{{:assign retour="?periode=%d&amp;"|args:$per.id}}}}{{{{/if}}}}

{{{{if $portee == "periode"}}}}{{{{:assign titre_portee=$per.titre}}}}{{{{elseif $portee == "annee"}}}}{{{{:assign titre_portee="année %d"|args:$an}}}}{{{{else}}}}{{{{:assign titre_portee="toutes les périodes"}}}}{{{{/if}}}}
{{{{:admin_header title="Statistiques — %s"|args:$titre_portee}}}}
{{{{:include file="_style.html"}}}}
<style>
.rs .rs-camemberts {{ display: flex; flex-wrap: wrap; gap: 1.5em; margin: 1em 0 2em; }}
.rs .rs-camembert {{ flex: 1 1 22em; background: #fff; border: 1px solid var(--rs-creme-bord); border-radius: .5em; padding: .8em 1em; }}
.rs .rs-camembert h3 {{ margin: 0 0 .5em; }}
.rs .rs-camembert .corps {{ display: flex; gap: 1em; align-items: center; flex-wrap: wrap; }}
.rs .rs-camembert svg {{ flex: 0 0 auto; }}
.rs .rs-legende {{ border-collapse: collapse; font-size: .9em; }}
.rs .rs-legende td {{ padding: .15em .4em; }}
.rs .rs-legende .pastille {{ display: inline-block; width: .9em; height: .9em; border-radius: .2em; vertical-align: middle; }}
</style>
<div class="rs">
{{{{if $per}}}}
	{{{{:include file="_menu_periode.html" per=$per actif="commandes"}}}}
	<p class="actions" style="clear: both;">{{{{:linkbutton shape="left" label="Retour aux commandes" href="commandes.html?periode=%d"|args:$per.id}}}}</p>
{{{{else}}}}
	<p class="actions">{{{{:linkbutton shape="left" label="Toutes les périodes" href="index.html"}}}}</p>
{{{{/if}}}}
<nav class="rs-onglets" style="clear: both;">
	{{{{if $per}}}}<a href="{{{{$retour|raw}}}}portee=periode" {{{{if $portee == "periode"}}}}class="actif"{{{{/if}}}}>{{{{$per.titre}}}}</a>{{{{/if}}}}
	{{{{#select DISTINCT CAST(substr(json_extract(document, '$.date_limite'), 1, 4) AS INTEGER) AS a FROM module_data_roue_solidaire
		WHERE json_extract(document, '$.type') = 'periode' AND substr(json_extract(document, '$.date_limite'), 1, 4) GLOB '[0-9][0-9][0-9][0-9]' ORDER BY a DESC;}}}}
		<a href="{{{{$retour|raw}}}}portee=annee&amp;an={{{{$a}}}}" {{{{if $portee == "annee" && $an == $a}}}}class="actif"{{{{/if}}}}>Année {{{{$a}}}}</a>
	{{{{/select}}}}
	<a href="{{{{$retour|raw}}}}portee=tout" {{{{if $portee == "tout"}}}}class="actif"{{{{/if}}}}>Toutes les périodes</a>
</nav>
<h2 class="ruler">Statistiques — {{{{$titre_portee}}}}</h2>
{{{{if $portee == "annee"}}}}<p class="help">L'année d'une période est celle de sa date limite de commande.</p>{{{{/if}}}}

{{{{#select COUNT(*) AS nb, SUM(o.lg != '' OR o.dp != '') AS notees, SUM(o.cout <= 0.004) AS sans_cout,
	replace(printf('%.2f', TOTAL(o.tot)), '.', ',') AS tot, replace(printf('%.2f', TOTAL(o.cout)), '.', ',') AS cout,
	replace(printf('%+.2f', TOTAL(o.tot) - TOTAL(o.cout)), '.', ',') AS bilan,
	CASE WHEN TOTAL(o.cout) > 0 THEN CAST(round(100 * TOTAL(o.tot) / TOTAL(o.cout)) AS INTEGER) ELSE NULL END AS taux
	FROM {ORD} AS o;
	:pid=$pid :portee=$portee :an=$an}}}}
	{{{{:assign .="st"}}}}
{{{{/select}}}}

{{{{if !$st.nb}}}}
	<p class="block help">Aucune commande pour l'instant.</p>
{{{{else}}}}
<p class="help">On compte des <strong>commandes</strong>, pas des personnes : une personne qui commande deux fois compte deux fois.
Les profils se notent dans la liste des commandes (« Commandes et paiements »). Les montants sont ceux des commandes
(sans les adhésions), qu'elles soient déjà payées ou non.</p>

<div class="rs-chiffres">
	<div class="rs-chiffre"><span class="lib">Commandes</span><span class="val">{{{{$st.nb}}}}</span></div>
	<div class="rs-chiffre"><span class="lib">Dont profil noté</span><span class="val">{{{{$st.notees}}}}</span></div>
	<div class="rs-chiffre"><span class="lib">Total commandé</span><span class="val">{{{{$st.tot}}}} €</span></div>
	<div class="rs-chiffre"><span class="lib">Coût producteurs</span><span class="val">{{{{$st.cout}}}} €</span></div>
	{{{{if $st.taux}}}}<div class="rs-chiffre"><span class="lib">Payé, en moyenne, par rapport au prix producteur</span><span class="val">{{{{$st.taux}}}} %</span></div>{{{{/if}}}}
</div>

<div class="rs-camemberts">
	{parts('lg','ll','Non renseigné')}
		{{{{:include file="_camembert.html" titre="Logement / accompagnement" parts=$j}}}}
	{{{{/select}}}}
	{parts('dp','ld','Non renseigné')}
		{{{{:include file="_camembert.html" titre="Dispositif" parts=$j}}}}
	{{{{/select}}}}
	{{{{#select json_array(
		json_object('lib', 'En dessous du prix producteur', 'n', TOTAL(c.cat = 1), 'nr', 0),
		json_object('lib', 'Au prix producteur (à 10 centimes près)', 'n', TOTAL(c.cat = 2), 'nr', 0),
		json_object('lib', 'Au-dessus du prix producteur', 'n', TOTAL(c.cat = 3), 'nr', 0)) AS j
		FROM (SELECT {CAT} AS cat FROM {ORD} AS o) AS c;
		:pid=$pid :portee=$portee :an=$an}}}}
		{{{{:include file="_camembert.html" titre="Prix choisis (par commande)" parts=$j}}}}
	{{{{/select}}}}
</div>
{{{{if $st.sans_cout}}}}<p class="help">{{{{$st.sans_cout}}}} commande(s) sans prix producteur connu ne sont pas comptées dans « Prix choisis ».</p>{{{{/if}}}}
<p class="help">« En dessous » : la commande est payée moins cher que ce qu'elle coûte à l'association (prix coup de pouce) ;
« au-dessus » : la personne a donné plus (prix soutien). Comparaison faite commande par commande, sur le total de la commande.</p>

{{{{if $portee != "periode"}}}}
<h3>Par période</h3>
	<table class="list" style="max-width: 60em;">
		<thead><tr><th>Période</th><th class="rs-num">Commandes</th><th class="rs-num">Total commandé</th><th class="rs-num">Coût producteurs</th>
			<th class="rs-num">Bilan solidarité</th><th class="rs-num">Payées en dessous du prix producteur</th></tr></thead>
		<tbody>
		{{{{#select pp.id AS idp, json_extract(pp.document, '$.titre') AS lib, COUNT(*) AS n,
			replace(printf('%.2f', TOTAL(o.tot)), '.', ',') AS tot, replace(printf('%.2f', TOTAL(o.cout)), '.', ',') AS cout,
			replace(printf('%+.2f', TOTAL(o.tot) - TOTAL(o.cout)), '.', ',') AS bilan,
			SUM({CAT} = 1) AS sous
			FROM {ORD} AS o, module_data_roue_solidaire AS pp WHERE pp.id = o.pid
			GROUP BY pp.id ORDER BY json_extract(pp.document, '$.date_limite') DESC;
			:pid=$pid :portee=$portee :an=$an}}}}
			<tr><th><a href="statistiques.html?periode={{{{$idp}}}}&amp;portee=periode">{{{{$lib}}}}</a></th><td class="rs-num">{{{{$n}}}}</td><td class="rs-num">{{{{$tot}}}} €</td><td class="rs-num">{{{{$cout}}}} €</td>
				<td class="rs-num">{{{{$bilan}}}} €</td><td class="rs-num">{{{{$sous}}}}</td></tr>
		{{{{/select}}}}
		<tr><th>Total</th><td class="rs-num"><strong>{{{{$st.nb}}}}</strong></td><td class="rs-num"><strong>{{{{$st.tot}}}} €</strong></td><td class="rs-num"><strong>{{{{$st.cout}}}} €</strong></td>
			<td class="rs-num"><strong>{{{{$st.bilan}}}} €</strong></td><td class="rs-num"></td></tr>
		</tbody>
	</table>
{{{{/if}}}}

<h3>Par logement / accompagnement</h3>
{tableau('lg','ll','Logement / accompagnement')}

<h3>Par dispositif</h3>
{tableau('dp','ld','Dispositif')}
{{{{/if}}}}
</div>

<p class="help" style="text-align: right; opacity: .5; font-size: .8em;">Roue solidaire — version 0.51</p>
{{{{:admin_footer}}}}
"""
open(D+'/statistiques.html','w').write(page)
