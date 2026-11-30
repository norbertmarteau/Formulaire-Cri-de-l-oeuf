// Page de commande (public.html, saisie.html) : panier en direct + champs d adhésion. Le serveur revérifie tout.
(function () {
	// Panier en direct. Sans JavaScript, le formulaire fonctionne quand même (tout est revérifié par le serveur).
	var form = document.getElementById('rs-form');
	var lignes = form.querySelectorAll('.rs-prod');
	var euros = function (x) { return x.toLocaleString('fr-FR', {minimumFractionDigits: 2, maximumFractionDigits: 2}); };
	var nombre = function (v) { v = (v || '').replace(',', '.').replace(/\s/g, ''); return /^\d*\.?\d+$|^\d+\.$/.test(v) ? parseFloat(v) : NaN; };

	function calculer() {
		var total = 0, nb = 0, html = '', erreurs = 0;
		lignes.forEach(function (l) {
			var q = l.querySelector('.rs-q'), p = l.querySelector('.rs-p');
			if (!q || !p) return;
			var pr = l.querySelector('.rs-pr');
			var vq = nombre(q.value), vp = nombre(p.value), cdp = parseFloat(l.dataset.cdp);
			var lt = l.querySelector('.rs-lt'), err = l.querySelector('.rs-err');
			var msg = '';
			if (vq > 0) {
				if (isNaN(vp)) msg = 'Indiquez votre prix pour ce produit.';
				else if (vp < cdp - 0.001) msg = 'Le prix minimum pour ce produit est ' + euros(cdp) + ' €.';
				if (pr) pr.required = true;
				if (pr && pr.value.trim() === '' && !msg) msg = 'Merci de préciser votre choix.';
			} else if (pr) {
				pr.required = false;
			}
			if (vq > 0 && !isNaN(vp)) {
				var m = Math.round(vq * vp * 100) / 100;
				lt.textContent = '= ' + euros(m) + ' €';
				if (!msg) {
					total += m; nb++;
					html += '<li>' + vq.toLocaleString('fr-FR') + ' × ' + l.dataset.nom.replace(/</g, '&lt;')
						+ (pr && pr.value.trim() ? ' — ' + pr.value.replace(/</g, '&lt;') : '')
						+ ' à ' + euros(vp) + ' € = <strong>' + euros(m) + ' €</strong></li>';
				}
			} else {
				lt.textContent = '';
			}
			err.textContent = msg;
			err.hidden = !msg;
			l.classList.toggle('erreur', !!msg);
			l.classList.toggle('choisi', vq > 0 && !msg);
			if (msg) erreurs++;
		});
		document.getElementById('rs-total').textContent = euros(Math.round(total * 100) / 100);
		document.getElementById('rs-nb').textContent = nb + (nb > 1 ? ' produits' : ' produit');
		document.getElementById('rs-liste').innerHTML = html || '<li>Votre panier est vide.</li>';
		return {nb: nb, erreurs: erreurs};
	}

	form.addEventListener('input', calculer);
	document.getElementById('rs-voir').onclick = function (e) {
		e.preventDefault();
		var ul = document.getElementById('rs-liste');
		ul.hidden = !ul.hidden;
		this.textContent = ul.hidden ? 'détail' : 'masquer';
	};
	form.addEventListener('submit', function (e) {
		var r = calculer(), msg = document.getElementById('rs-msg');
		msg.hidden = true;
		if (r.erreurs) {
			e.preventDefault();
			msg.textContent = 'Certaines lignes sont à corriger (en rouge).';
			msg.hidden = false;
			form.querySelector('.rs-prod.erreur').scrollIntoView({behavior: 'smooth', block: 'center'});
		} else if (!r.nb) {
			e.preventDefault();
			msg.textContent = 'Votre panier est vide : indiquez une quantité et votre prix pour au moins un produit.';
			msg.hidden = false;
		}
	});
	calculer();
})();

// Adhésion : les champs adresse / montant n'apparaissent que si « je souhaiterais devenir adhérent·e » est coché
(function () {
	var bloc = document.getElementById('rs-adh-details');
	if (!bloc) return;
	function maj() {
		var r = document.querySelector('input[name="adhesion"]:checked');
		var actif = !!(r && r.value === 'souhaite');
		bloc.hidden = !actif;
		bloc.querySelectorAll('input').forEach(function (i) { i.required = actif; });
	}
	document.querySelectorAll('input[name="adhesion"]').forEach(function (r) { r.addEventListener('change', maj); });
	maj();
})();
