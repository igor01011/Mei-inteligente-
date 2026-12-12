"""Gera artes-quiz.html com os criativos dos anúncios do quiz (Q1–Q4), feed 1080x1350 e stories 1080x1920."""
import pathlib
base = pathlib.Path(__file__).resolve().parent

def arte(id_, tag, titulo, sub, visual, tema="verde", stories=False):
    return f'''<section class="arte {tema}{' st' if stories else ''}" id="{id_}">
<div class="tag">{tag}</div><h1>{titulo}</h1><p class="sub">{sub}</p>
<div class="vis">{visual}</div>
<div class="cta"><span>Teste grátis · 3 min · sem cadastro</span><b>Fazer o teste →</b></div></section>'''

def tela(conteudo, etapa="Pergunta 3 de 13", pct=23):
    """Moldura de celular com o topo do quiz."""
    return f'''<div class="cel"><div class="topo"><div class="lin"><span>Diagnóstico <i>MEI 2027</i></span><small>{etapa}</small></div>
<div class="barra"><u style="width:{pct}%"></u></div></div><div class="corpo">{conteudo}</div></div>'''

pergunta = tela('''<div class="bl">BLOCO 1 DE 3 · SEU NEGÓCIO E O TETO</div>
<h2>Em 2026, quanto entrou por mês no seu MEI, em média?</h2>
<div class="op"><b>A</b>Até R$ 5 mil</div><div class="op"><b>B</b>De R$ 5 mil a R$ 6.750</div>
<div class="op sel"><b>C</b>De R$ 6.750 a R$ 8.100</div><div class="op"><b>D</b>Mais de R$ 8.100</div>''')

def nota(stories=False):
    return tela('''<div class="bl c">SEU DIAGNÓSTICO</div>
<div class="anel"><svg viewBox="0 0 200 200"><circle cx="100" cy="100" r="80" stroke="#EEF2F7" stroke-width="20" fill="none"/>
<circle cx="100" cy="100" r="80" stroke="#38BDF8" stroke-width="20" fill="none" stroke-linecap="round" stroke-dasharray="502" stroke-dashoffset="150" transform="rotate(-90 100 100)"/></svg>
<div class="v">?<small>de 100</small></div></div>
<div class="area"><span>Faturamento e teto</span><span>?/100</span></div><div class="b"><u style="width:62%;background:#94A3B8"></u></div>
<div class="area"><span>Dívidas e perdão</span><span>?/100</span></div><div class="b"><u style="width:45%;background:#94A3B8"></u></div>
<div class="area"><span>Declaração e lucro</span><span>?/100</span></div><div class="b"><u style="width:78%;background:#94A3B8"></u></div>''', "Resultado", 100)

projecao = tela('''<div class="bl">SUA PROJEÇÃO · EXEMPLO</div>
<div class="proj"><small>Mantendo a sua média, você fatura em 2027</small><div class="valor">R$ 88.800</div>
<div class="teto"><u style="width:80.7%"></u><i style="left:100%"></i></div>
<div class="leg"><span>R$ 0</span><span>Teto R$ 110 mil</span></div></div>
<div class="cabe">Ainda cabem <b>R$ 21.200</b> no seu teto</div>''', "Resultado", 100)

perdao = tela('''<div class="bl">BLOCO 1 DE 3 · DÍVIDAS E PERDÃO</div>
<h2>Hoje você tem algum DAS atrasado?</h2>
<div class="op"><b>A</b>Não, está tudo em dia</div><div class="op sel"><b>B</b>Sim, alguns meses</div>
<div class="op"><b>C</b>Sim, vários meses</div><div class="op"><b>D</b>Não sei dizer</div>''', "Pergunta 1 de 13", 8)

artes = [
 arte("q1", "TESTE GRÁTIS · LEI NOVA DO MEI", "Seu MEI está pronto <em>para 2027?</em>",
      "13 perguntas sobre teto, perdão das dívidas e declaração. O resultado sai na hora.", pergunta),
 arte("q2", "DIAGNÓSTICO MEI 2027", "Qual é a <em>nota</em> do seu MEI para 2027?",
      "Responda o teste e veja a sua nota de 0 a 100, com o que corrigir antes de janeiro.", nota(), tema="creme"),
 arte("q3", "TETO DE R$ 110 MIL", "Quanto ainda cabe <em>no seu teto?</em>",
      "Diga quanto entra por mês e o teste calcula a sua projeção para 2027.", projecao),
 arte("q4", "PERDÃO DAS DÍVIDAS · LC 238/2026", "Seu MEI pode ter as dívidas <em>perdoadas?</em>",
      "O perdão tem condição. Veja em 3 minutos como está o seu MEI.", perdao, tema="creme"),
 arte("sq2", "DIAGNÓSTICO MEI 2027", "Qual é a nota do seu MEI <em>para 2027?</em>",
      "Teste grátis: teto, perdão e declaração.", nota(True), stories=True),
 arte("sq4", "PERDÃO DAS DÍVIDAS", "Seu MEI pode ter as dívidas <em>perdoadas?</em>",
      "O perdão tem condição. Faça o teste grátis.", perdao, stories=True),
]

html = f'''<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><link rel="stylesheet" href="marca.css"><style>
body{{margin:0;background:#888}}
.arte{{width:1080px;height:1350px;box-sizing:border-box;padding:76px 76px;position:relative;overflow:hidden;font-family:var(--corpo);margin-bottom:20px;display:flex;flex-direction:column}}
.arte.st{{height:1920px;padding:210px 76px 280px}}
.verde{{background:linear-gradient(rgba(255,255,255,.04) 2px,transparent 2px) 0 0/60px 60px,linear-gradient(90deg,rgba(255,255,255,.04) 2px,transparent 2px) 0 0/60px 60px,linear-gradient(165deg,#0B1F3A,#0F2B55);color:#fff}}
.creme{{background:var(--creme);color:var(--texto)}}
.tag{{font:600 26px var(--titulo);letter-spacing:.18em;color:var(--amarelo);border-left:6px solid currentColor;padding-left:18px}}
.creme .tag{{color:var(--verde)}}
h1{{font:800 84px/1.05 var(--titulo);margin:24px 0 0;letter-spacing:-.035em}}
.st h1{{font-size:104px}}
h1 em{{font-style:normal;color:var(--amarelo)}} .creme h1 em{{color:var(--verde)}} .creme h1{{color:var(--verde-esc)}}
.sub{{font-size:36px;line-height:1.35;margin:24px 0 0;opacity:.92;max-width:920px}}
.vis{{flex:1;min-height:0;display:flex;align-items:center;justify-content:center;margin:34px 0}}
.cta{{display:flex;justify-content:space-between;align-items:center;background:#fff;color:var(--verde-esc);border-radius:14px;padding:28px 36px;font:700 31px var(--titulo)}}
.cta b{{background:var(--azul-vivo);color:#fff;padding:16px 28px;border-radius:10px;font-size:30px;white-space:nowrap}}
.creme .cta{{background:var(--verde-esc);color:#fff}}
/* celular */
.cel{{width:640px;max-height:100%;background:#fff;border-radius:44px;border:14px solid #0A1628;box-shadow:0 30px 70px rgba(0,0,0,.35);overflow:hidden;color:var(--texto);display:flex;flex-direction:column}}
.st .cel{{width:640px;zoom:1.1}}
.topo{{background:#0B1F3A;color:#fff;padding:26px 30px 22px}}
.lin{{display:flex;justify-content:space-between;align-items:center;font:700 26px var(--titulo)}} .lin i{{font-style:normal;color:#38BDF8}} .lin small{{font:500 20px var(--corpo);color:#C8D3E3}}
.barra{{height:8px;background:rgba(255,255,255,.18);border-radius:8px;margin-top:16px}} .barra u{{display:block;height:100%;background:#38BDF8;border-radius:8px}}
.corpo{{padding:30px 30px 34px;background:#F6F8FB}}
.bl{{font:700 17px var(--titulo);letter-spacing:.14em;color:var(--verde)}} .bl.c{{text-align:center}}
.corpo h2{{font:800 33px/1.2 var(--titulo);color:var(--verde-esc);margin:10px 0 18px;letter-spacing:-.01em}}
.op{{display:flex;align-items:center;gap:16px;background:#fff;border:3px solid #E2E8F0;border-radius:16px;padding:17px 18px;font:500 24px var(--corpo);margin-top:12px}}
.op b{{flex:none;width:40px;height:40px;border-radius:10px;background:#EAF0FD;color:var(--verde);font:700 20px/40px var(--titulo);text-align:center}}
.op.sel{{border-color:var(--verde);background:#EAF0FD}} .op.sel b{{background:var(--verde);color:#fff}}
.anel{{width:250px;height:250px;margin:14px auto 18px;position:relative}} .anel svg{{width:100%;height:100%}}
.anel .v{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;font:800 96px/1 var(--titulo);color:var(--verde-esc)}}
.anel .v small{{font:600 22px var(--corpo);color:var(--cinza);margin-top:6px}}
.area{{display:flex;justify-content:space-between;font:600 22px var(--corpo);margin-top:14px}}
.b{{height:14px;background:#EEF2F7;border-radius:14px;margin-top:8px;overflow:hidden}} .b u{{display:block;height:100%;border-radius:14px}}
.proj{{background:#fff;border-radius:18px;padding:26px;margin-top:16px;border:2px solid #E2E8F0}}
.proj small{{font-size:22px;color:var(--cinza)}} .valor{{font:800 70px var(--titulo);color:var(--verde-esc);letter-spacing:-.02em;margin:6px 0 18px}}
.teto{{height:26px;background:#EEF2F7;border-radius:26px;position:relative}} .teto u{{display:block;height:100%;background:var(--verde);border-radius:26px}}
.teto i{{position:absolute;top:-10px;bottom:-10px;width:5px;margin-left:-5px;background:#DC2626;border-radius:3px}}
.leg{{display:flex;justify-content:space-between;font:600 19px var(--corpo);color:var(--cinza);margin-top:12px}}
.cabe{{margin-top:18px;background:#DCFCE7;color:#166534;border-radius:14px;padding:20px 22px;font:600 26px var(--corpo);text-align:center}} .cabe b{{font-weight:800}}
</style></head><body>{"".join(artes)}</body></html>'''
(base / "artes-quiz.html").write_text(html); print("artes-quiz ok")
