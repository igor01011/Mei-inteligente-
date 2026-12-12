"""Gera painel.html: imagem do Painel da planilha com os dados de exemplo (dados-exemplo.json,
calculados pela própria planilha recalculada)."""
import json, pathlib
base = pathlib.Path(__file__).resolve().parent
d = json.load(open(base / "dados-exemplo.json"))
k = d["kpi"]
def brl(v): return ("R$ " + f"{v:,.2f}").replace(",", "X").replace(".", ",").replace("X", ".")
meses = d["meses"]
rows = "".join(f"<tr><td>{m[0]}</td><td>{brl(m[1]) if m[3] else '-'}</td><td>{brl(m[2]) if m[3] else '-'}</td><td><b>{brl(m[3]) if m[3] else '-'}</b></td><td>{brl(m[4]) if m[4] else '-'}</td><td>{brl(m[5]) if m[3] else '-'}</td><td>{brl(m[6])}</td><td>{m[7]*100:.1f}%</td></tr>" for m in meses)
# chart
W,H,P=520,230,40; mx=120000
pts=[(P+i*(W-2*P)/11, H-P-(m[6]/mx)*(H-2*P)) for i,m in enumerate(meses[:6])]
poly=" ".join(f"{x:.1f},{y:.1f}" for x,y in pts)
yt=H-P-(110000/mx)*(H-2*P)
chart=f'''<svg viewBox="0 0 {W} {H}" width="100%"><text x="{W/2}" y="20" text-anchor="middle" font-family="Inter" font-weight="700" font-size="14" fill="#1C2421">Faturamento acumulado x teto</text>
<line x1="{P}" y1="{H-P}" x2="{W-P/2}" y2="{H-P}" stroke="#999"/><line x1="{P}" y1="{P/2}" x2="{P}" y2="{H-P}" stroke="#999"/>
<line x1="{P}" y1="{yt:.1f}" x2="{W-P/2}" y2="{yt:.1f}" stroke="#C00000" stroke-width="2.5" stroke-dasharray="8 6"/>
<text x="{W-P/2}" y="{yt-6:.1f}" text-anchor="end" font-family="Inter" font-size="11" fill="#C00000">Teto R$ 110 mil</text>
<polyline points="{poly}" fill="none" stroke="#1F7A4D" stroke-width="4" stroke-linejoin="round"/>
{"".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="#1F7A4D"/>' for x,y in pts)}
{"".join(f'<text x="{P+i*(W-2*P)/11:.1f}" y="{H-P+16}" text-anchor="middle" font-family="Inter" font-size="10" fill="#666">{m[0][:3]}</text>' for i,m in enumerate(meses))}
</svg>'''
pct=k["% do teto já usado"]
html=f"""<!DOCTYPE html><html><head><meta charset="utf-8"><link rel="stylesheet" href="marca.css"><style>
body{{margin:0;background:#fff;font-family:Inter;width:1200px}}
.bar{{background:#1F7A4D;color:#fff;padding:10px 18px;font:600 15px Inter;display:flex;gap:14px;align-items:center}}
.bar i{{width:12px;height:12px;border-radius:50%;background:#ffffff55;display:inline-block}}
.fx{{border-bottom:1px solid #ddd;padding:6px 18px;font:13px Inter;color:#555;background:#f8f8f8}}
.wrap{{padding:22px 28px;display:grid;grid-template-columns:1fr 1fr;gap:22px}}
h1{{font:800 26px Poppins;color:#1F7A4D;margin:0 0 4px}}
.sub{{color:#666;font-size:14px;margin-bottom:12px}}
.kpis{{display:grid;grid-template-columns:1fr 1fr;gap:10px}}
.k{{border:1px solid #dde5e0;border-radius:10px;padding:10px 14px}}
.k small{{color:#5B6661;font-size:12px;display:block}} .k b{{font:700 21px Poppins;color:#1C2421}}
.k.v{{background:#E8F5EE;border-color:#bfe0cd}} .k.v b{{color:#1F7A4D}}
.sit{{grid-column:1/-1;background:#C6EFCE;border-radius:10px;padding:12px 14px;font:700 17px Poppins;color:#0F5132;display:flex;justify-content:space-between}}
.meter{{grid-column:1/-1;height:16px;border-radius:9px;background:#eef1ef;overflow:hidden}}
.meter span{{display:block;height:100%;width:{pct*100:.1f}%;background:linear-gradient(90deg,#1F7A4D,#2B9A63)}}
table{{border-collapse:collapse;width:100%;font-size:12.5px;grid-column:1/-1}}
th{{background:#1F7A4D;color:#fff;padding:7px 8px;text-align:right;font-weight:600}} th:first-child,td:first-child{{text-align:left}}
td{{padding:6px 8px;border-bottom:1px solid #eee;text-align:right}}
.tabs{{display:flex;gap:2px;padding:0 18px;background:#f1f1f1;border-top:1px solid #ddd;font:13px Inter}}
.tabs span{{padding:8px 14px;color:#555}} .tabs span.on{{background:#fff;color:#1F7A4D;font-weight:700;border-bottom:3px solid #1F7A4D}}
.chart{{border:1px solid #dde5e0;border-radius:10px;padding:8px}}
</style></head><body>
<div class="bar"><i></i><i></i><i></i>&nbsp; planilha-mei-2027.xlsx</div>
<div class="fx">fx &nbsp;=MAX(0;B7-B4)</div>
<div class="wrap">
 <div><h1>Painel do MEI</h1><div class="sub">Ano de controle: 2027 · dados de exemplo (jan–jun)</div>
  <div class="kpis">
   <div class="k"><small>Faturado no ano</small><b>{brl(k["Faturado no ano (R$)"])}</b></div>
   <div class="k v"><small>Quanto ainda cabe no teto</small><b>{brl(k["Quanto ainda cabe no teto (R$)"])}</b></div>
   <div class="k"><small>% do teto já usado</small><b>{pct*100:.1f}%</b></div>
   <div class="k v"><small>Lucro estimado</small><b>{brl(d["lucro"])}</b></div>
   <div class="meter"><span></span></div>
   <div class="sit"><span>Situação: {k["Situação"]}</span><span style="font-weight:600;font-size:14px">Projeção: {brl(k["Projeção para o ano, no ritmo atual (R$)"])}</span></div>
  </div></div>
 <div class="chart">{chart}</div>
 <table><tr><th>Mês</th><th>Comércio</th><th>Serviços</th><th>Total</th><th>Despesas</th><th>Lucro</th><th>Acumulado</th><th>% teto</th></tr>{rows}</table>
</div>
<div class="tabs"><span>Como usar</span><span class="on">Painel</span><span>Configuração</span><span>Lançamentos</span><span>Despesas</span><span>Calendário</span><span>Resumo DASN</span><span>Checklist Perdão</span></div>
</body></html>"""
(base / "painel.html").write_text(html); print("painel.html ok")
