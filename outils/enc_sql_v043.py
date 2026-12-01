# Fragments SQL « encaissements » (0.38). D = expression du document JSON de la commande (d.document ou :doc).
MODES="('especes', 'cheque', 'gentiane_papier', 'gentiane_numerique')"
def DA(D): return f"(CASE WHEN json_extract({D}, '$.adhesion') = 'souhaite' THEN COALESCE(CAST(json_extract({D}, '$.adh_montant') AS REAL), 0) ELSE 0 END)"
def _E(D,k,leg): return (f"(CASE WHEN json_type({D}, '$.encaissements') = 'array' THEN (SELECT TOTAL(CAST(json_extract(e.value, '$.{k}') AS REAL)) FROM json_each({D}, '$.encaissements') AS e)"
    f" WHEN COALESCE(json_extract({D}, '$.paye'), 0) = 1 THEN {leg} ELSE 0 END)")
def EM(D): return _E(D,'m',f"CAST(json_extract({D}, '$.total') AS REAL)")
def EA(D): return _E(D,'a',DA(D))
def RM(D): return f"round(CAST(json_extract({D}, '$.total') AS REAL) - {EM(D)}, 2)"
def RA(D): return f"round({DA(D)} - {EA(D)}, 2)"
def RESTE(D): return f"round(CAST(json_extract({D}, '$.total') AS REAL) - {EM(D)} + {DA(D)} - {EA(D)}, 2)"
def ENC(D): return f"round({EM(D)} + {EA(D)}, 2)"
def ETAT(D):
    r=RESTE(D); e=ENC(D)
    return (f"(CASE WHEN abs({e}) < 0.005 AND {r} > 0.004 THEN 'non' WHEN abs({r}) < 0.005 THEN 'paye'"
            f" WHEN {r} > 0 THEN 'complement' ELSE 'rendre' END)")
def ENTREES(D):
    # liste réelle, ou reprise d'un « payé » d'avant la 0.38
    return (f"(CASE WHEN json_type({D}, '$.encaissements') = 'array' THEN json_extract({D}, '$.encaissements')"
            f" WHEN COALESCE(json_extract({D}, '$.paye'), 0) = 1 THEN json_array(json_object('m', CAST(json_extract({D}, '$.total') AS REAL), 'a', {DA(D)},"
            f" 'mode', CASE WHEN json_extract({D}, '$.paiement') IN {MODES} THEN json_extract({D}, '$.paiement') ELSE 'especes' END,"
            f" 'le', COALESCE(json_extract({D}, '$.paye_le'), ''), 'par', COALESCE(json_extract({D}, '$.paye_par'), ''), 'reprise', 1))"
            f" ELSE json_array() END)")
def AJOUT(D,mode,le,par):
    # ajoute un encaissement du reste dû (part commande m, part adhésion a) : positif = encaissé, négatif = rendu
    return f"json_insert({ENTREES(D)}, '$[#]', json_object('m', {RM(D)}, 'a', {RA(D)}, 'mode', {mode}, 'le', {le}, 'par', {par}))"
LIB_MODE="CASE json_extract(e.value, '$.mode') WHEN 'especes' THEN 'espèces' WHEN 'cheque' THEN 'chèque' WHEN 'gentiane_papier' THEN 'Gentiane papier' WHEN 'gentiane_numerique' THEN 'Gentiane numérique' ELSE COALESCE(json_extract(e.value, '$.mode'), '') END"
def DEJA(D):
    t="(CAST(json_extract(e.value, '$.m') AS REAL) + CAST(json_extract(e.value, '$.a') AS REAL))"
    return (f"(SELECT group_concat(CASE WHEN {t} < 0 THEN 'rendu ' ELSE '' END || replace(printf('%.2f', abs({t})), '.', ',') || ' € ' || {LIB_MODE}"
            f" || CASE WHEN COALESCE(json_extract(e.value, '$.le'), '') != '' THEN ' le ' || substr(json_extract(e.value, '$.le'), 1, 5) ELSE '' END, ' ; ')"
            f" FROM json_each({ENTREES(D)}) AS e)")
