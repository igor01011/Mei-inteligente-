"""Ilustrações em SVG do Kit MEI 2027 (usadas no guia, na página e nas artes)."""
V="#1F7A4D"; VE="#0F3D2A"; VC="#E8F5EE"; A="#F5B700"; AC="#FFF4D1"; R="#C0392B"; RC="#FDECEA"; C="#5B6661"; T="#1C2421"
FT="font-family:Poppins,Inter,sans-serif"

def teto():
    bars=[("2026",81,"R$ 81 mil",C),("2027",110,"R$ 110 mil",V),("2028",140,"R$ 140 mil",VE)]
    out=[]
    for i,(ano,v,lab,cor) in enumerate(bars):
        x=70+i*170; h=v*1.6; y=270-h
        out.append(f'<rect x="{x}" y="{y}" width="110" height="{h}" rx="12" fill="{cor}"/>')
        out.append(f'<text x="{x+55}" y="{y-14}" text-anchor="middle" style="{FT};font-weight:700;font-size:22px" fill="{T}">{lab}</text>')
        out.append(f'<text x="{x+55}" y="300" text-anchor="middle" style="{FT};font-weight:600;font-size:20px" fill="{C}">{ano}</text>')
    out.append(f'<rect x="230" y="20" width="130" height="30" rx="15" fill="{A}"/><text x="295" y="41" text-anchor="middle" style="{FT};font-weight:700;font-size:15px" fill="{VE}">+36%</text>')
    return f'<svg viewBox="0 0 560 320" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Teto do MEI: 81 mil em 2026, 110 mil em 2027, 140 mil em 2028">{"".join(out)}<line x1="40" y1="270" x2="530" y2="270" stroke="{C}" stroke-width="2"/></svg>'

def proporcional():
    meses="JFMAMJJASOND"; out=[]
    for i,m in enumerate(meses):
        on=i>=3; x=20+i*44
        out.append(f'<rect x="{x}" y="40" width="38" height="56" rx="8" fill="{V if on else "#E3E8E5"}"/>')
        out.append(f'<text x="{x+19}" y="76" text-anchor="middle" style="{FT};font-weight:700;font-size:18px" fill="{"#fff" if on else C}">{m}</text>')
    out.append(f'<text x="20" y="26" style="{FT};font-weight:600;font-size:15px" fill="{C}">Abriu em abril → 9 meses de atividade</text>')
    out.append(f'<text x="20" y="132" style="{FT};font-weight:700;font-size:20px" fill="{T}">R$ 110.000 ÷ 12 × 9 = <tspan fill="{V}">R$ 82.500</tspan></text>')
    return f'<svg viewBox="0 0 560 150" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Teto proporcional: abriu em abril, 9 meses, 82.500 reais">{"".join(out)}</svg>'

def faixas():
    return f'''<svg viewBox="0 0 560 170" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Faixas: até o teto, até 20% acima, mais de 20% acima">
<rect x="20" y="40" width="300" height="46" rx="10" fill="{V}"/><rect x="320" y="40" width="110" height="46" fill="{A}"/><rect x="430" y="40" width="110" height="46" rx="10" fill="{R}"/>
<rect x="420" y="40" width="20" height="46" fill="{R}"/>
<text x="170" y="70" text-anchor="middle" style="{FT};font-weight:700;font-size:17px" fill="#fff">Dentro do teto ✓</text>
<text x="375" y="70" text-anchor="middle" style="{FT};font-weight:700;font-size:15px" fill="{VE}">até +20%</text>
<text x="485" y="70" text-anchor="middle" style="{FT};font-weight:700;font-size:15px" fill="#fff">+20%</text>
<text x="320" y="30" text-anchor="middle" style="{FT};font-weight:600;font-size:13px" fill="{C}">teto</text><line x1="320" y1="34" x2="320" y2="92" stroke="{T}" stroke-width="2"/>
<text x="170" y="118" text-anchor="middle" style="font-family:Inter;font-size:14px" fill="{T}">Continua MEI normalmente</text>
<text x="375" y="114" text-anchor="middle" style="font-family:Inter;font-size:12px" fill="{T}">Paga o excesso</text><text x="375" y="130" text-anchor="middle" style="font-family:Inter;font-size:12px" fill="{T}">e vira ME no</text><text x="375" y="146" text-anchor="middle" style="font-family:Inter;font-size:12px" fill="{T}">ano seguinte</text>
<text x="485" y="114" text-anchor="middle" style="font-family:Inter;font-size:12px" fill="{T}">Pode valer</text><text x="485" y="130" text-anchor="middle" style="font-family:Inter;font-size:12px" fill="{T}">desde janeiro ⚠️</text>
</svg>'''

def pix():
    sim=["Pix de cliente pagando venda","Venda no cartão (valor cheio)","Dinheiro recebido por serviço"]
    nao=["Pix da sua conta pessoal","Dinheiro de parente ou amigo","Empréstimo do banco","Reembolso de compra"]
    def col(x,titulo,itens,cor,claro,ic):
        o=[f'<rect x="{x}" y="10" width="260" height="250" rx="16" fill="{claro}"/>',
           f'<text x="{x+20}" y="48" style="{FT};font-weight:800;font-size:20px" fill="{cor}">{titulo}</text>']
        for i,t in enumerate(itens):
            y=88+i*42
            o.append(f'<circle cx="{x+32}" cy="{y-6}" r="12" fill="{cor}"/><text x="{x+32}" y="{y-1}" text-anchor="middle" style="font-family:Inter;font-weight:800;font-size:14px" fill="#fff">{ic}</text>')
            o.append(f'<text x="{x+54}" y="{y}" style="font-family:Inter;font-size:14.5px" fill="{T}">{t}</text>')
        return "".join(o)
    return f'<svg viewBox="0 0 560 270" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="O que conta e o que não conta como faturamento">{col(10,"CONTA",sim,V,VC,"✓")}{col(290,"NÃO CONTA",nao,R,RC,"✕")}</svg>'

def perdao():
    cards=[("ENTRA",V,VC,["Dívidas federais do MEI","Até 13/10/2026","Na Dívida Ativa ou não"]),
           ("FICA DE FORA",R,RC,["ICMS e ISS","Bancos e fornecedores","Devolução do já pago"]),
           ("CONDIÇÃO",VE,AC,["DAS de 2027 em dia","(fontes citam jan–jul)","⚠️ adesão: aguarde a"," regulamentação"])]
    o=[]
    for i,(t,cor,claro,it) in enumerate(cards):
        x=10+i*183
        o.append(f'<rect x="{x}" y="10" width="170" height="210" rx="16" fill="{claro}"/><rect x="{x}" y="10" width="170" height="44" rx="16" fill="{cor}"/><rect x="{x}" y="38" width="170" height="16" fill="{cor}"/>')
        o.append(f'<text x="{x+85}" y="39" text-anchor="middle" style="{FT};font-weight:800;font-size:15px" fill="#fff">{t}</text>')
        for j,s in enumerate(it):
            o.append(f'<text x="{x+14}" y="{86+j*30}" style="font-family:Inter;font-size:13.5px" fill="{T}">{s}</text>')
    return f'<svg viewBox="0 0 560 230" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Perdão das dívidas: o que entra, o que fica de fora e a condição">{"".join(o)}</svg>'

def das():
    return f'''<svg viewBox="0 0 560 150" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Composição do DAS">
<rect x="10" y="30" width="330" height="60" rx="12" fill="{V}"/><text x="175" y="66" text-anchor="middle" style="{FT};font-weight:700;font-size:17px" fill="#fff">INSS: 5% do salário mínimo</text>
<text x="352" y="68" style="{FT};font-weight:800;font-size:26px" fill="{C}">+</text>
<rect x="378" y="30" width="80" height="60" rx="12" fill="{A}"/><text x="418" y="58" text-anchor="middle" style="{FT};font-weight:700;font-size:15px" fill="{VE}">ICMS</text><text x="418" y="78" text-anchor="middle" style="font-family:Inter;font-size:13px" fill="{VE}">R$ 1</text>
<rect x="468" y="30" width="80" height="60" rx="12" fill="{A}"/><text x="508" y="58" text-anchor="middle" style="{FT};font-weight:700;font-size:15px" fill="{VE}">ISS</text><text x="508" y="78" text-anchor="middle" style="font-family:Inter;font-size:13px" fill="{VE}">R$ 5</text>
<text x="10" y="122" style="font-family:Inter;font-size:14px" fill="{T}">Comércio/indústria paga ICMS · serviços paga ISS · quem faz os dois paga os dois.</text>
<text x="10" y="142" style="font-family:Inter;font-size:14px" fill="{C}">Vence todo dia 20. Valor atualizado todo ano no app MEI.</text></svg>'''

def linha_ano():
    marcos=[("JAN","DAS + conferir perdão",V),("MAI","DASN até 31/05",R),("JUL","Último DAS citado p/ perdão",VE),("OUT","Perto de 80%? Contador",A),("DEZ","Planejar 2028",V)]
    o=[f'<line x1="40" y1="70" x2="520" y2="70" stroke="#C9D3CE" stroke-width="6" stroke-linecap="round"/>']
    for i,(m,t,cor) in enumerate(marcos):
        x=40+i*120
        o.append(f'<circle cx="{x}" cy="70" r="20" fill="{cor}"/><text x="{x}" y="76" text-anchor="middle" style="{FT};font-weight:800;font-size:12px" fill="#fff">{m}</text>')
        words=t.split(); l1=" ".join(words[:2]); l2=" ".join(words[2:])
        o.append(f'<text x="{x}" y="116" text-anchor="middle" style="font-family:Inter;font-weight:600;font-size:13px" fill="{T}">{l1}</text><text x="{x}" y="134" text-anchor="middle" style="font-family:Inter;font-size:13px" fill="{T}">{l2}</text>')
    o.append(f'<text x="40" y="30" style="{FT};font-weight:700;font-size:16px" fill="{C}">2027 em 5 marcos · DAS todo dia 20</text>')
    return f'<svg viewBox="0 0 560 150" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Linha do tempo de 2027">{"".join(o)}</svg>'

def icone_planilha(size=120):
    return f'''<svg width="{size}" height="{size}" viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg"><rect x="14" y="10" width="92" height="100" rx="12" fill="#fff"/>
<rect x="14" y="10" width="92" height="24" rx="12" fill="{A}"/><rect x="14" y="26" width="92" height="8" fill="{A}"/>
<g fill="{VC}"><rect x="24" y="44" width="30" height="10" rx="3"/><rect x="60" y="44" width="36" height="10" rx="3"/><rect x="24" y="60" width="30" height="10" rx="3"/><rect x="60" y="60" width="36" height="10" rx="3"/></g>
<rect x="24" y="80" width="10" height="20" rx="2" fill="{V}"/><rect x="40" y="72" width="10" height="28" rx="2" fill="{V}"/><rect x="56" y="84" width="10" height="16" rx="2" fill="{V}"/><rect x="72" y="76" width="10" height="24" rx="2" fill="{V}"/><rect x="88" y="66" width="8" height="34" rx="2" fill="{A}"/></svg>'''
