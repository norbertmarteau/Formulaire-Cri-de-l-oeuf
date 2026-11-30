/*
	Roue solidaire — lecture d'un tableur (.ods ou .csv) dans le navigateur, pour « Importer des produits (tableur) ».
	Le fichier n'est envoyé nulle part : il est lu ici, transformé en liste de produits, montré en aperçu,
	puis seule cette liste est envoyée au serveur, qui revérifie tout (noms, prix, cases, icônes).
	Formats : .ods (LibreOffice, premier onglet) et .csv (séparateur ; , ou tabulation, UTF-8 ou Windows).
*/
(function (racine) {
	'use strict';

	// ---------- En-têtes reconnus (sans accents ni espaces, en minuscules) ----------
	var COLONNES = {
		producteur: ['producteur', 'producteurouproductrice', 'producteurice', 'categorie', 'producteuroucategorie'],
		lieu: ['lieuduproducteur', 'lieu', 'lieuproducteur'],
		nom: ['produit', 'nomduproduit', 'nom'],
		cond: ['conditionnement'],
		cdp: ['prixcoupdepouce', 'coupdepouce'],
		prod: ['prixproducteur', 'prixproductrice', 'prixproducteurice'],
		sol: ['prixsoutien', 'soutien', 'prixsolidaire', 'prixdesoutien'],
		libelle: ['libelleduprix', 'libelleprix'],
		local: ['local'],
		bio: ['bio'],
		conversion: ['enconversionbio', 'conversionbio', 'enconversion'],
		precision: ['apreciser', 'apreciserquestion', 'precision', 'question'],
		description: ['description'],
		stock: ['stock'],
		icone: ['icone']
	};
	var OBLIGATOIRES = { producteur: 'Producteur', nom: 'Produit', cdp: 'Prix coup de pouce', prod: 'Prix producteur', sol: 'Prix soutien' };

	function normal(s) {
		return String(s || '').normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/[^a-z0-9]/g, '');
	}
	function oui(v) { return ['oui', 'o', 'x', '1', 'vrai', 'true', 'yes'].indexOf(normal(v)) >= 0; }
	function prix(v) {
		var s = String(v == null ? '' : v).replace(/\s|€| /g, '').replace(',', '.');
		if (s === '') return null;
		var n = Number(s);
		return isFinite(n) ? Math.round(n * 100) / 100 : NaN;
	}

	// ---------- CSV ----------
	function lireCSV(texte) {
		texte = texte.replace(/^﻿/, '');
		var premiere = texte.split(/\r?\n/)[0] || '';
		var sep = [';', '\t', ','].sort(function (a, b) { return premiere.split(b).length - premiere.split(a).length; })[0];
		var lignes = [], ligne = [], champ = '', guil = false;
		for (var i = 0; i < texte.length; i++) {
			var c = texte[i];
			if (guil) {
				if (c === '"') { if (texte[i + 1] === '"') { champ += '"'; i++; } else { guil = false; } }
				else champ += c;
			} else if (c === '"') { guil = true; }
			else if (c === sep) { ligne.push(champ); champ = ''; }
			else if (c === '\n' || c === '\r') {
				if (c === '\r' && texte[i + 1] === '\n') i++;
				ligne.push(champ); lignes.push(ligne); ligne = []; champ = '';
			} else champ += c;
		}
		if (champ !== '' || ligne.length) { ligne.push(champ); lignes.push(ligne); }
		return lignes;
	}
	function decoderTexte(buf) {
		var t = new TextDecoder('utf-8').decode(buf);
		if (t.indexOf('�') >= 0) { try { t = new TextDecoder('windows-1252').decode(buf); } catch (e) {} }
		return t;
	}

	// ---------- ODS (zip contenant content.xml) ----------
	function lireZipFichier(buf, nomCherche) {
		var v = new DataView(buf), u8 = new Uint8Array(buf);
		var fin = -1;
		for (var i = buf.byteLength - 22; i >= Math.max(0, buf.byteLength - 70000); i--) {
			if (v.getUint32(i, true) === 0x06054b50) { fin = i; break; }
		}
		if (fin < 0) return Promise.reject(new Error('Ce fichier .ods semble abîmé.'));
		var n = v.getUint16(fin + 10, true), p = v.getUint32(fin + 16, true);
		for (var k = 0; k < n; k++) {
			var meth = v.getUint16(p + 10, true), tc = v.getUint32(p + 20, true);
			var ln = v.getUint16(p + 28, true), le = v.getUint16(p + 30, true), lc = v.getUint16(p + 32, true);
			var off = v.getUint32(p + 42, true);
			var nom = new TextDecoder('utf-8').decode(u8.subarray(p + 46, p + 46 + ln));
			if (nom === nomCherche) {
				var debut = off + 30 + v.getUint16(off + 26, true) + v.getUint16(off + 28, true);
				var donnees = u8.slice(debut, debut + tc);
				if (meth === 0) return Promise.resolve(new TextDecoder('utf-8').decode(donnees));
				if (meth !== 8 || typeof DecompressionStream === 'undefined') {
					return Promise.reject(new Error('Ce navigateur ne sait pas ouvrir les .ods : enregistrez le tableau en .csv.'));
				}
				var flux = new Blob([donnees]).stream().pipeThrough(new DecompressionStream('deflate-raw'));
				return new Response(flux).text();
			}
			p += 46 + ln + le + lc;
		}
		return Promise.reject(new Error('Ce fichier n\'est pas un tableur .ods.'));
	}
	function lireODS(xml, DP) {
		var doc = new (DP || DOMParser)().parseFromString(xml, 'application/xml');
		var NS_T = 'urn:oasis:names:tc:opendocument:xmlns:table:1.0';
		var NS_O = 'urn:oasis:names:tc:opendocument:xmlns:office:1.0';
		var NS_X = 'urn:oasis:names:tc:opendocument:xmlns:text:1.0';
		var table = doc.getElementsByTagNameNS(NS_T, 'table')[0];
		if (!table) return [];
		var lignes = [];
		var trs = table.getElementsByTagNameNS(NS_T, 'table-row');
		for (var r = 0; r < trs.length && lignes.length < 2000; r++) {
			var tr = trs[r], ligne = [];
			for (var c = tr.firstChild; c; c = c.nextSibling) {
				if (c.nodeType !== 1 || c.namespaceURI !== NS_T) continue;
				if (c.localName !== 'table-cell' && c.localName !== 'covered-table-cell') continue;
				var type = c.getAttributeNS(NS_O, 'value-type'), val;
				if (type === 'float' || type === 'currency' || type === 'percentage') val = c.getAttributeNS(NS_O, 'value');
				else {
					var ps = c.getElementsByTagNameNS(NS_X, 'p'), morceaux = [];
					for (var j = 0; j < ps.length; j++) morceaux.push(ps[j].textContent);
					val = morceaux.join('\n');
				}
				var rep = parseInt(c.getAttributeNS(NS_T, 'number-columns-repeated') || '1', 10);
				if (val === '' && rep > 50) rep = 1; // colonnes vides répétées jusqu'au bout de la feuille
				for (var k = 0; k < Math.min(rep, 100); k++) ligne.push(val);
			}
			var repL = parseInt(tr.getAttributeNS(NS_T, 'number-rows-repeated') || '1', 10);
			var vide = ligne.every(function (x) { return String(x).trim() === ''; });
			if (vide) { if (repL > 1) continue; }
			for (var m = 0; m < Math.min(repL, 500); m++) lignes.push(ligne);
		}
		return lignes;
	}

	// ---------- Lignes du tableau -> produits ----------
	function versProduits(lignes, icones) {
		var res = { produits: [], erreurs: [], ignorees: 0 };
		var h = -1, idx = {};
		for (var i = 0; i < Math.min(lignes.length, 10) && h < 0; i++) {
			var norm = lignes[i].map(normal);
			if (norm.indexOf('produit') >= 0 && norm.indexOf('producteur') >= 0) h = i;
		}
		if (h < 0) { res.erreurs.push('La ligne des titres (« Producteur », « Produit »…) est introuvable : utilisez le gabarit.'); return res; }
		var titres = lignes[h].map(normal);
		Object.keys(COLONNES).forEach(function (cle) {
			for (var j = 0; j < titres.length; j++) if (COLONNES[cle].indexOf(titres[j]) >= 0) { idx[cle] = j; break; }
		});
		var manquent = Object.keys(OBLIGATOIRES).filter(function (c) { return idx[c] === undefined; });
		if (manquent.length) {
			res.erreurs.push('Colonne(s) manquante(s) : ' + manquent.map(function (c) { return '« ' + OBLIGATOIRES[c] + ' »'; }).join(', ') + '.');
			return res;
		}
		var lieux = {}, dernierProd = '';
		for (var r = h + 1; r < lignes.length; r++) {
			var L = lignes[r], get = function (c) { return idx[c] === undefined ? '' : String(L[idx[c]] == null ? '' : L[idx[c]]).trim(); };
			if (L.every(function (x) { return String(x).trim() === ''; })) continue;
			var prodNom = get('producteur') || dernierProd;
			var nom = get('nom');
			if (!nom) { res.ignorees++; continue; }
			dernierProd = prodNom;
			var num = r + 1, pb = [];
			if (!prodNom) pb.push('producteur manquant');
			var cdp = prix(get('cdp')), pp = prix(get('prod')), so = prix(get('sol'));
			if (cdp === null || isNaN(cdp) || cdp <= 0) pb.push('prix coup de pouce');
			if (pp === null || isNaN(pp) || pp <= 0) pb.push('prix producteur');
			if (so === null || isNaN(so) || so <= 0) pb.push('prix soutien');
			var st = get('stock'), stock = '';
			if (st !== '') { stock = prix(st); if (isNaN(stock) || stock < 0) { pb.push('stock'); stock = ''; } }
			var ic = get('icone'), code = '';
			if (ic) { code = icones[normal(ic)] || ''; if (!code) pb.push('icône « ' + ic + ' » inconnue'); }
			if (pb.length) { res.erreurs.push('Ligne ' + num + ' (' + nom + ') : ' + pb.join(', ') + '.'); continue; }
			var cleP = prodNom.toLowerCase();
			if (get('lieu') && !lieux[cleP]) lieux[cleP] = get('lieu');
			res.produits.push({
				ligne: num, producteur: prodNom, lieu: '', nom: nom, conditionnement: get('cond'),
				prix_cdp: cdp, prix_prod: pp, prix_sol: so, libelle_prix: get('libelle'),
				local: oui(get('local')), bio: oui(get('bio')), conversion: oui(get('conversion')),
				precision: get('precision'), description: get('description'), stock: stock, icone: code
			});
		}
		res.produits.forEach(function (p) { p.lieu = lieux[p.producteur.toLowerCase()] || ''; });
		if (!res.produits.length && !res.erreurs.length) res.erreurs.push('Aucun produit trouvé dans le tableau.');
		return res;
	}

	function lireFichier(fichier) {
		var nom = (fichier.name || '').toLowerCase();
		return fichier.arrayBuffer().then(function (buf) {
			if (/\.ods$/.test(nom)) return lireZipFichier(buf, 'content.xml').then(function (xml) { return lireODS(xml); });
			if (/\.(csv|txt)$/.test(nom)) return lireCSV(decoderTexte(buf));
			if (/\.xlsx?$/.test(nom)) throw new Error('Les fichiers Excel ne sont pas lus directement : dans Excel ou LibreOffice, « Enregistrer sous » au format .ods ou .csv.');
			throw new Error('Format non reconnu : choisissez un fichier .ods ou .csv.');
		});
	}

	// ---------- Page ----------
	function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
	function euros(n) { return n.toFixed(2).replace('.', ',') + ' €'; }
	function brancher() {
		var champ = document.getElementById('rs-fichier');
		if (!champ) return;
		var sortie = document.getElementById('rs-apercu'), json = document.getElementById('rs-lignes'), bouton = document.querySelector('button[name="importer"]');
		var icones = {};
		document.querySelectorAll('#rs-icones-ref option').forEach(function (o) {
			if (!o.value) return;
			icones[normal(o.textContent)] = o.value; icones[normal(o.value)] = o.value;
		});
		var bloquer = function (b) { if (bouton) { bouton.disabled = b; } };
		bloquer(true);
		champ.addEventListener('change', function () {
			json.value = ''; sortie.innerHTML = ''; bloquer(true);
			if (!champ.files || !champ.files[0]) return;
			sortie.innerHTML = '<p>Lecture du fichier…</p>';
			lireFichier(champ.files[0]).then(function (lignes) {
				var r = versProduits(lignes, icones), h = '';
				if (r.erreurs.length) {
					h += '<div class="block error"><p><strong>À corriger dans le tableur avant d\'importer :</strong></p><ul>'
						+ r.erreurs.map(function (e) { return '<li>' + esc(e) + '</li>'; }).join('') + '</ul></div>';
				}
				if (r.produits.length) {
					var prods = {};
					r.produits.forEach(function (p) { prods[p.producteur.toLowerCase()] = 1; });
					h += '<p><strong>' + r.produits.length + ' produit(s)</strong> de <strong>' + Object.keys(prods).length + ' producteur(s)</strong> prêts à être ajoutés :</p>';
					h += '<table class="list"><thead><tr><th>Ligne</th><th>Producteur</th><th>Produit</th><th>Conditionnement</th>'
						+ '<th class="rs-num">Coup de pouce</th><th class="rs-num">Producteur</th><th class="rs-num">Soutien</th><th>Étiquettes</th></tr></thead><tbody>';
					r.produits.forEach(function (p) {
						h += '<tr><td>' + p.ligne + '</td><td>' + esc(p.producteur) + '</td><th>' + esc(p.nom) + '</th><td>' + esc(p.conditionnement) + '</td>'
							+ '<td class="rs-num">' + euros(p.prix_cdp) + '</td><td class="rs-num">' + euros(p.prix_prod) + '</td><td class="rs-num">' + euros(p.prix_sol) + '</td><td>'
							+ (p.local ? '<span class="rs-badge rs-local">LOCAL</span>' : '') + (p.bio ? '<span class="rs-badge rs-bio">BIO</span>' : '')
							+ (p.conversion ? '<span class="rs-badge rs-conversion">EN CONVERSION BIO</span>' : '') + '</td></tr>';
					});
					h += '</tbody></table>';
				}
				if (r.ignorees) h += '<p class="help">' + r.ignorees + ' ligne(s) sans nom de produit ignorée(s).</p>';
				sortie.innerHTML = h;
				if (r.produits.length && !r.erreurs.length) { json.value = JSON.stringify(r.produits); bloquer(false); }
			}).catch(function (e) {
				sortie.innerHTML = '<div class="block error">' + esc(e.message || e) + '</div>';
			});
		});
	}

	if (typeof module !== 'undefined' && module.exports) {
		module.exports = { lireCSV: lireCSV, lireODS: lireODS, lireZipFichier: lireZipFichier, versProduits: versProduits, normal: normal };
	} else if (typeof document !== 'undefined') {
		if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', brancher); else brancher();
	}
})(this);
