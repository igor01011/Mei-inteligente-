import subprocess, pathlib, re
import figuras as F
base = pathlib.Path(__file__).resolve().parent
partes = []
for f in sorted((base.parent / "bonus").glob("*.md")):
    h = subprocess.run(["pandoc", "-f", "gfm", "-t", "html5", "--wrap=none"], input=f.read_text(), capture_output=True, text=True, check=True).stdout
    h = re.sub(r'<h1 id="[^"]*">', '<h2 class="cap">', h, count=1).replace("</h1>", "</h2>", 1)
    if "recibo" in f.name:
        h = re.sub(r'<hr />(.*?)<hr />', r'<div class="recibo">\1</div>', h, count=1, flags=re.S)
    partes.append(h)
body = "\n".join(partes)
body = re.sub(r'<input type="checkbox"[^>]*>', '<span class="box"></span>', body)
doc = f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><title>Bônus do Kit MEI 2027</title>
<link rel="stylesheet" href="marca.css"><link rel="stylesheet" href="guia.css"><style>
.capa h1{{font-size:64pt}} ul.task-list{{list-style:none;padding-left:0}} .task-list li{{padding:1.4mm 0;border-bottom:1px dashed var(--linha)}}
.box{{display:inline-block;width:4.2mm;height:4.2mm;border:1.6px solid var(--verde);border-radius:1mm;margin-right:2.5mm;vertical-align:-0.6mm}}
h2.cap:first-of-type{{page-break-before:avoid}} ol li{{margin-bottom:3mm}} code{{font-family:Inter}} .recibo{{border:2px solid var(--verde);border-radius:4mm;padding:8mm 10mm;margin:6mm 0;line-height:2.1;font-size:11.5pt}} .recibo p{{margin:0 0 2mm}}
</style></head><body>
<section class="capa"><div class="capa-topo">KIT MEI 2027 · BÔNUS</div>
<div class="capa-meio"><div class="capa-sobre">Ferramentas prontas para usar</div><h1>4 bônus<br><span>MEI 2027</span></h1>
<p class="capa-sub">Checklist de fechamento do ano · Calendário 2027 · Modelo de recibo · 10 prompts de IA</p></div>
<div class="capa-icone">{F.icone_planilha(170)}</div>
<div class="capa-rodape">Kit MEI 2027 · Produto independente, sem vínculo com o governo ou o Sebrae</div></section>
<main>{body}</main></body></html>"""
(base / "bonus.html").write_text(doc); print("bonus.html ok")
