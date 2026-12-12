"""Gera artes.html com os criativos dos anúncios (1080x1350 feed e 1080x1920 stories)."""
import pathlib
import figuras as F
base = pathlib.Path(__file__).resolve().parent
def arte(id_, tag, titulo, sub, visual, cta="Kit MEI 2027 · R$ 27", tema="verde", stories=False):
    return f'''<section class="arte {tema}{' st' if stories else ''}" id="{id_}">
<div class="tag">{tag}</div><h1>{titulo}</h1><p class="sub">{sub}</p>
<div class="vis">{visual}</div>
<div class="cta"><span>{cta}</span><b>Saiba mais →</b></div></section>'''
img = lambda src, cls="": f'<img class="{cls}" src="../imagens/{src}">'
artes = [
 arte("a1", "TETO DO MEI 2027", "Quanto você ainda pode faturar <em>em 2027?</em>", "O teto sobe para R$ 110 mil, mas até 31/12 ainda vale R$ 81 mil.", F.teto()),
 arte("a2", "ATENÇÃO, MEI", "Esse Pix <em>não</em> é faturamento.", "Transferência pessoal, empréstimo e reembolso não entram na conta do teto.", F.pix(), tema="creme"),
 arte("a3", "LC 238/2026", "Perdão das dívidas do MEI: <em>tem condição.</em>", "Veja o que entra, o que fica de fora e o que fazer em 2027.", F.perdao()),
 arte("a4", "ANTES DE PAGAR", "Leia isto antes de pagar DAS atrasado.", "O que já foi pago não é devolvido. Entenda o perdão primeiro.", '<svg viewBox="0 0 200 200" style="width:420px;background:none;padding:0"><path d="M100 18 L188 172 H12 Z" fill="#F59E0B" stroke="#92400E" stroke-width="6" stroke-linejoin="round"/><rect x="92" y="70" width="16" height="58" rx="6" fill="#0B1F3A"/><circle cx="100" cy="148" r="9" fill="#0B1F3A"/></svg>', tema="amarelo"),
 arte("a5", "DECLARAÇÃO ANUAL", "DASN pronta <em>para copiar.</em>", "Lance o que recebeu e a planilha entrega os números da declaração.", img("planilha-painel.png", "print"), tema="creme"),
 arte("a6", "KIT MEI 2027", "Seu MEI organizado <em>para 2027.</em>", "Guia da lei nova + planilha de teto, DAS e DASN + 4 bônus.", img("mockup-kit.png", "mock")),
 arte("s1", "TETO DO MEI 2027", "Quanto ainda cabe no seu teto?", "Guia + planilha que faz a conta por você.", img("mockup-kit.png", "mock"), stories=True),
]
html = f'''<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><link rel="stylesheet" href="marca.css"><style>
body{{margin:0;background:#888}}
.arte{{width:1080px;height:1350px;box-sizing:border-box;padding:80px 76px;position:relative;overflow:hidden;font-family:var(--corpo);margin-bottom:20px;display:flex;flex-direction:column}}
.arte.st{{height:1920px;padding:150px 76px 200px}}
.verde{{background:linear-gradient(rgba(255,255,255,.04) 2px,transparent 2px) 0 0/60px 60px,linear-gradient(90deg,rgba(255,255,255,.04) 2px,transparent 2px) 0 0/60px 60px,linear-gradient(165deg,#0B1F3A,#0F2B55);color:#fff}}
.creme{{background:var(--creme);color:var(--texto)}}
.amarelo{{background:#fff;color:var(--verde-esc);border-top:18px solid var(--alerta)}}
.tag{{font:600 28px var(--titulo);letter-spacing:.2em;color:var(--amarelo);border-left:6px solid currentColor;padding-left:18px}}
.creme .tag{{color:var(--verde)}} .amarelo .tag{{color:var(--alerta-esc)}}
h1{{font:800 88px/1.05 var(--titulo);margin:26px 0 0;letter-spacing:-.035em}}
.st h1{{font-size:108px}}
h1 em{{font-style:normal;color:var(--amarelo)}} .creme h1 em{{color:var(--verde)}} .amarelo h1 em{{color:var(--vermelho)}}
.sub{{font-size:38px;line-height:1.35;margin:28px 0 0;opacity:.92;max-width:900px}}
.vis{{flex:1;min-height:0;display:flex;align-items:center;justify-content:center;margin:30px 0}}
.vis svg{{width:100%;background:#fff;border-radius:16px;padding:34px;box-sizing:border-box}}
.creme .vis svg{{box-shadow:0 20px 50px rgba(15,61,42,.12)}}
.vis .print{{max-width:100%;max-height:100%;object-fit:contain;border-radius:22px;box-shadow:0 24px 60px rgba(0,0,0,.25);transform:rotate(-2deg)}}
.vis .mock{{max-width:108%;max-height:100%;object-fit:contain;border-radius:30px}}
.grande{{font-size:340px;line-height:1}}
.cta{{display:flex;justify-content:space-between;align-items:center;background:#fff;color:var(--verde-esc);border-radius:14px;padding:30px 38px;font:700 34px var(--titulo)}}
.cta b{{background:var(--azul-vivo);color:#fff;padding:16px 28px;border-radius:10px;font-size:30px}}
.amarelo .cta{{background:var(--verde-esc);color:#fff}}
.creme .cta{{background:var(--verde-esc);color:#fff}}
.creme .cta b{{color:#fff}}
</style></head><body>{"".join(artes)}</body></html>'''
(base / "artes.html").write_text(html); print("artes ok")
