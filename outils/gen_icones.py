# Régénère _icone.html, _icones_options.html, _icones_palette.html (et la planche PDF) à partir de icones.py.
# Usage : python3 gen_icones.py <dossier icones.py> <dossier du module> [planche.pdf version]
import sys, os, re, importlib.util
src, mod = sys.argv[1], sys.argv[2]
spec = importlib.util.spec_from_file_location('icones', os.path.join(src, 'icones.py'))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
I = m.I
ATTR = 'viewBox="0 0 24 24" fill="none" stroke="%s" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"'
COUL = '{{$couleur|or:"currentColor"}}'
# 1. _icone.html
out = "{{* Dessine l'icône de clé $nom (rien si vide ou inconnue). Option : couleur (sinon couleur du texte). *}}"
for n, (k, (lib, svg)) in enumerate(I.items()):
    out += '{{%s $nom == "%s"}}<svg class="rs-ico" %s>%s</svg>' % ('if' if n == 0 else 'elseif', k, ATTR % COUL, svg.replace('"currentColor"', '"' + COUL + '"'))
out += '{{/if}}'
open(os.path.join(mod, '_icone.html'), 'w').write(out)
# 2. _icones_options.html
out = '{{* Options d\'un <select> d\'icône. Variable reçue : choix (clé actuelle). *}}<option value="">— aucune —</option>'
for k, (lib, svg) in I.items():
    out += '<option value="%s" {{if $choix == "%s"}}selected="selected"{{/if}}>%s</option>' % (k, k, lib)
open(os.path.join(mod, '_icones_options.html'), 'w').write(out)
# 3. _icones_palette.html : on remplace seulement la ligne de la palette
p = os.path.join(mod, '_icones_palette.html')
t = open(p).read()
pal = '<div id="rs-palette" hidden>' + ''.join('<span data-k="%s"><svg class="rs-ico" %s>%s</svg></span>' % (k, ATTR % 'currentColor', svg) for k, (lib, svg) in I.items()) + '</div>'
t = re.sub(r'<div id="rs-palette" hidden>.*?</div>', lambda _: pal, t, count=1, flags=re.S)
open(p, 'w').write(t)
# 4. planche PDF
if len(sys.argv) > 4:
    pdf, version = sys.argv[3], sys.argv[4]
    pol = open(os.path.join(mod, '_polices.html')).read().split('*}}', 1)[1]
    logo = re.sub(r'\{\{.*?\}\}', '', open(os.path.join(mod, '_logo_oeuf.html')).read())
    cells = ''.join('<div class="c"><svg viewBox="0 0 24 24" width="34" height="34" fill="none" stroke="#3d7a2a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">%s</svg><b>%s</b><code>%s</code></div>'
                    % (svg.replace('currentColor', '#3d7a2a'), lib, k) for k, (lib, svg) in I.items())
    html = '''<html><head><meta charset="utf-8">%s<style>
@page{size:A4;margin:12mm 12mm 14mm;@bottom-center{content:"La Roue solidaire — icônes du module (version %s) — page " counter(page);font:7pt "Open Sans";color:#999}}
body{font-family:"Open Sans";font-size:8pt;color:#333}
.t{display:flex;align-items:center;gap:5mm;border-bottom:2px dotted #f08a1c;padding-bottom:2mm;margin-bottom:3mm}
.t img{height:16mm}h1{font-family:"Londrina Solid";color:#f08a1c;font-size:22pt;margin:0;font-weight:400}
.st{font-family:"Londrina Solid";color:#7cb342;font-size:11pt}
.c{display:inline-block;vertical-align:top;width:33mm;height:27mm;margin:1mm;border:1px solid #e3e0d0;border-radius:2mm;text-align:center;padding-top:3mm;box-sizing:border-box;page-break-inside:avoid}
.c b{display:block;font-size:7.5pt;margin-top:1mm}.c code{display:block;color:#aaa;font:6.5pt "Open Sans"}
</style></head><body><div class="t">%s<div><h1>Les icônes de la Roue solidaire</h1><div class="st">%d icônes — nom affiché dans le menu déroulant</div></div></div>
<p>En gras, le nom tel qu'il apparaît dans le menu déroulant « Icône » (fiche produit, tableau des producteurs). En gris, le code interne de l'icône. Pour en ajouter de nouvelles, il suffit de demander.</p>
<div class="g">%s</div></body></html>''' % (pol, version, logo, len(I), cells)
    import weasyprint
    weasyprint.HTML(string=html).write_pdf(pdf)
print(len(I), 'icônes')
