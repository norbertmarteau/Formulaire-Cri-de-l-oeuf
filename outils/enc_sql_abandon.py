# Fragments SQL des encaissements À JOUR (0.44 → 0.48) : reprend enc_sql_v043.py et ajoute l'abandon (impayé),
# l'état calculé en une sous-requête (requêtes plus courtes : la 0.44 trop longue a cassé commandes.html).
# 0.44 : abandon (impayé) — champ commande.abandon = {m, a, le, par, motif} : diminue le reste dû, n'est pas de l'argent.
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'enc_sql_v043.py')).read())
_RM,_RA,_RESTE,_ETAT=RM,RA,RESTE,ETAT
def ABM(D): return f"COALESCE(CAST(json_extract({D}, '$.abandon.m') AS REAL), 0)"
def ABA(D): return f"COALESCE(CAST(json_extract({D}, '$.abandon.a') AS REAL), 0)"
def RM(D): return f"round(CAST(json_extract({D}, '$.total') AS REAL) - {EM(D)} - {ABM(D)}, 2)"
def RA(D): return f"round({DA(D)} - {EA(D)} - {ABA(D)}, 2)"
def RESTE(D): return f"round(CAST(json_extract({D}, '$.total') AS REAL) - {EM(D)} - {ABM(D)} + {DA(D)} - {EA(D)} - {ABA(D)}, 2)"
def ETAT(D):
    r=RESTE(D); e=ENC(D)
    return (f"(CASE WHEN json_type({D}, '$.abandon') = 'object' AND abs({r}) < 0.005 THEN 'impaye'"
            f" WHEN abs({e}) < 0.005 AND {r} > 0.004 THEN 'non' WHEN abs({r}) < 0.005 THEN 'paye'"
            f" WHEN {r} > 0 THEN 'complement' ELSE 'rendre' END)")
def AJOUT(D,mode,le,par):
    return f"json_insert({ENTREES(D)}, '$[#]', json_object('m', {RM(D)}, 'a', {RA(D)}, 'mode', {mode}, 'le', {le}, 'par', {par}))"
_ETAT_LONG=ETAT
def ETAT(D):
    # reste et encaissé calculés UNE fois (sous-requête) : requêtes plus courtes
    return (f"(SELECT CASE WHEN x.ab AND abs(x.r) < 0.005 THEN 'impaye' WHEN abs(x.e) < 0.005 AND x.r > 0.004 THEN 'non'"
            f" WHEN abs(x.r) < 0.005 THEN 'paye' WHEN x.r > 0 THEN 'complement' ELSE 'rendre' END"
            f" FROM (SELECT {RESTE(D)} AS r, {ENC(D)} AS e, json_type({D}, '$.abandon') = 'object' AS ab) AS x)")
