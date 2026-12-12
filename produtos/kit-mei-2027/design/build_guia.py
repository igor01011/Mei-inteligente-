import re, subprocess, pathlib, html
import figuras as F
base = pathlib.Path(__file__).resolve().parent
md = (base.parent / "guia-mei-2027.md").read_text()
md = md.split("## Como usar este guia", 1)[1]; md = "## Como usar este guia" + md
body = subprocess.run(["pandoc", "-f", "gfm", "-t", "html5", "--wrap=none"], input=md, capture_output=True, text=True, check=True).stdout

def fig(svg, leg): return f'<figure class="fig">{svg}<figcaption>{leg}</figcaption></figure>'
inserts = {
    "1-o-mei-em-2027-em-1-página": fig(F.teto(), "O teto de faturamento do MEI pela LC 238/2026."),
    "3-se-você-abriu-o-mei-no-meio-do-ano-o-teto-proporcional": fig(F.proporcional(), "Exemplo de teto proporcional em 2027."),
    "4-passei-do-teto-e-agora": fig(F.faixas(), "As três faixas de faturamento em relação ao teto."),
    "5-esse-pix-não-é-faturamento": fig(F.pix(), "O que entra e o que não entra no faturamento."),
    "6-o-perdão-das-dívidas-do-mei": fig(F.perdao(), "Perdão de dívidas do MEI (LC 238/2026), segundo as fontes consultadas."),
    "7-das-a-guia-de-todo-mês": fig(F.das(), "Do que é feito o DAS do MEI."),
    "9-seu-plano-de-2027-mês-a-mês": fig(F.linha_ano(), "Os marcos de 2027."),
}
for hid, f in inserts.items():
    pat = re.compile(r'(<h2 id="' + re.escape(hid) + r'">.*?</h2>)', re.S)
    body, n = pat.subn(lambda m: m.group(1) + f, body, count=1)
    assert n == 1, hid
# planilha screenshot after chapter 2
body = body.replace('<h2 id="3-se-você-abriu', '<figure class="fig foto"><img src="../imagens/planilha-painel.png" alt="Painel da Planilha MEI 2027"><figcaption>O Painel da Planilha MEI 2027 com dados de exemplo.</figcaption></figure>\n<h2 id="3-se-você-abriu', 1)
# callouts
body = re.sub(r'<blockquote>\s*<p>📊', '<blockquote class="planilha"><p>📊', body)
body = re.sub(r'<blockquote>\s*<p>✅', '<blockquote class="planilha"><p>✅', body)
body = re.sub(r'<p>⚠️ <strong>Em aberto', '<p class="aberto">⚠️ <strong>Em aberto', body)
body = re.sub(r'<h3[^>]*>⚠️ Em aberto</h3>\s*<ul>', '<div class="aberto-box"><h3>⚠️ Em aberto</h3><ul>', body)
body = body.replace('</ul>\n<h3 id="o-que-fazer-agora">', '</ul></div>\n<h3 id="o-que-fazer-agora">', 1)
# chapters start on new page
body = re.sub(r'<h2 id="(\d+)-', r'<h2 class="cap" id="\1-', body)

aviso = """<p><strong>Antes de começar.</strong> Este guia explica, em linguagem simples, a Lei Complementar 238/2026 e as obrigações do MEI. Ele <strong>não substitui um contador</strong>. A lei foi sancionada em 21/10/2026, e alguns detalhes ainda dependem de regulamentação da Receita Federal e do Comitê Gestor do Simples Nacional. Onde as informações ainda estão em aberto, este guia avisa com o selo <strong>⚠️ Em aberto</strong>. Quando houver novidade oficial, você recebe a versão atualizada sem pagar nada a mais.</p>"""

doc = f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><title>Guia MEI 2027</title>
<link rel="stylesheet" href="marca.css"><link rel="stylesheet" href="guia.css"></head><body>
<section class="capa">
  <div class="capa-topo">KIT MEI 2027 · GUIA PRÁTICO</div>
  <div class="capa-meio">
    <div class="capa-sobre">A nova lei do MEI explicada</div>
    <h1>MEI<br><span>2027</span></h1>
    <p class="capa-sub">Teto de R$ 110 mil, perdão das dívidas, DAS e declaração anual — com um plano mês a mês.</p>
    <ul class="capa-chips"><li>LC 238/2026</li><li>Linguagem simples</li><li>Com planilha</li></ul>
  </div>
  <div class="capa-icone">{F.icone_planilha(170)}</div>
  <div class="capa-rodape">Versão 1.0 · dez/2026 · Produto independente</div>
</section>
<section class="intro">{aviso}</section>
<main>{body}</main>
<section class="contracapa"><h2>Agora é com você.</h2><p>Abra a <strong>Planilha MEI 2027</strong>, lance as entradas da semana e veja quanto ainda cabe no seu teto.</p><p class="pequeno">Kit MEI 2027 · conteúdo informativo, não substitui orientação contábil. Confira sempre em gov.br/mei.</p></section>
</body></html>"""
(base / "guia.html").write_text(doc)
print("guia.html ok")
