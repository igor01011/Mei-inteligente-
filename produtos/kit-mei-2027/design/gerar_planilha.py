import sys
from datetime import date
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.comments import Comment

out = sys.argv[1]
F = "Arial"
VERDE = "0B1F3A"; AZUL = "1E4FD8"; CLARO = "EAF0FD"; AMARELO = "FFF2CC"
h = Font(name=F, bold=True, color="FFFFFF", size=11)
hf = PatternFill("solid", fgColor=VERDE)
inp = PatternFill("solid", fgColor=AMARELO)
blue = Font(name=F, color="0000FF")
norm = Font(name=F)
bold = Font(name=F, bold=True)
title = Font(name=F, bold=True, size=16, color=VERDE)
thin = Side(style="thin", color="BBBBBB")
box = Border(left=thin, right=thin, top=thin, bottom=thin)
BRL = 'R$ #,##0.00;-R$ #,##0.00;"-"'
PCT = '0.0%;-0.0%;"-"'

wb = Workbook()

def header(ws, row, cols):
    for i, c in enumerate(cols, 1):
        cell = ws.cell(row=row, column=i, value=c)
        cell.font = h; cell.fill = hf; cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True); cell.border = box

# ---------- Como usar ----------
ws = wb.active; ws.title = "Como usar"
ws["A1"] = "Planilha MEI 2027 — Kit MEI 2027"; ws["A1"].font = title
linhas = [
    "Para que serve: saber quanto você já faturou, quanto ainda cabe no teto do MEI, quais guias pagar e o que declarar na DASN.",
    "",
    "PASSO A PASSO",
    "1. Aba Configuração: confira o ano, o teto e o mês em que o seu MEI foi aberto (células AMARELAS).",
    "2. Aba Lançamentos: lance cada entrada de dinheiro. Escolha o TIPO na lista — só venda e serviço contam como faturamento.",
    "3. Aba Despesas (opcional): lance os gastos do negócio para ver o seu lucro de verdade.",
    "4. Aba Painel: veja o total faturado, quanto ainda cabe no teto e o alerta de risco. Não precisa digitar nada lá.",
    "5. Aba Calendário: marque cada DAS pago. Para manter o perdão da LC 238/2026, as fontes indicam pagar em dia os DAS de 2027.",
    "6. Aba Resumo DASN: no ano seguinte, copie esses números na Declaração Anual (DASN-SIMEI).",
    "7. Aba Checklist Perdão: veja se você provavelmente se encaixa no perdão de dívidas.",
    "",
    "LEGENDA DE CORES",
    "Fundo amarelo = você preenche.   Texto azul = número fixo que você pode mudar.   Texto preto = fórmula (não apague).",
    "",
    "DICA: quer declarar 2026 (DASN entregue até 31/05/2027)? Faça uma cópia, mude o ano para 2026 e o teto para R$ 81.000 na Configuração.",
    "",
    "AVISO: esta planilha é uma ferramenta de organização, não substitui contador. As regras da LC 238/2026 ainda dependem de",
    "regulamentação da Receita Federal e do Comitê Gestor do Simples Nacional. Confira sempre no Portal do Empreendedor (gov.br/mei).",
]
for i, t in enumerate(linhas, 3):
    c = ws.cell(row=i, column=1, value=t); c.font = bold if t.isupper() and t else norm
ws["A17"].fill = inp
ws.column_dimensions["A"].width = 130

# ---------- Configuração ----------
cf = wb.create_sheet("Configuração")
cf["A1"] = "Configuração"; cf["A1"].font = title
rows = [
    ("Ano de controle", 2027, None, "Ano que você está controlando."),
    ("Teto anual do MEI (R$)", 110000, BRL, "LC 238/2026: R$ 81 mil em 2026, R$ 110 mil em 2027, R$ 140 mil em 2028. Fonte: Agência Brasil, 21/10/2026."),
    ("Ano de abertura do MEI", 2020, None, "Se o MEI foi aberto no ano de controle, o teto é proporcional."),
    ("Mês de abertura do MEI (1 a 12)", 1, None, "Usado só se o MEI foi aberto no ano de controle."),
    ("Margem de tolerância acima do teto", 0.2, PCT, "Regra do excesso de até 20%: passar até 20% leva ao desenquadramento no ano seguinte; acima disso, o desenquadramento pode retroagir. Confirme com contador."),
    ("Alerta de atenção a partir de", 0.8, PCT, "Quando o faturamento passar deste % do teto, o Painel avisa."),
]
header(cf, 3, ["Item", "Valor", "Explicação"])
for i, (a, v, fmt, e) in enumerate(rows, 4):
    cf.cell(row=i, column=1, value=a).font = norm
    c = cf.cell(row=i, column=2, value=v); c.font = blue; c.fill = inp; c.border = box
    if fmt: c.number_format = fmt
    cf.cell(row=i, column=3, value=e).font = norm
cf["A11"] = "Teto que vale para você neste ano (R$)"; cf["A11"].font = bold
cf["B11"] = "=IF(B6=B4,B5/12*(13-B7),B5)"; cf["B11"].number_format = BRL; cf["B11"].font = bold
cf["C11"] = "Proporcional: teto ÷ 12 × meses de atividade, quando o MEI foi aberto no próprio ano."
cf["A12"] = "Limite máximo com a tolerância (R$)"; cf["B12"] = "=B11*(1+B8)"; cf["B12"].number_format = BRL
cf.column_dimensions["A"].width = 40; cf.column_dimensions["B"].width = 18; cf.column_dimensions["C"].width = 110

# ---------- Lançamentos ----------
lc = wb.create_sheet("Lançamentos")
header(lc, 1, ["Data", "Descrição", "Tipo de entrada", "Forma de recebimento", "Valor (R$)", "Conta como faturamento?", "Comércio/Indústria (R$)", "Serviços (R$)", "Mês"])
TIPOS = ["Venda de mercadoria", "Prestação de serviço", "Transferência pessoal (não é faturamento)", "Empréstimo (não é faturamento)", "Devolução/reembolso (não é faturamento)", "Dinheiro meu colocado no negócio (não é faturamento)"]
lists = wb.create_sheet("Listas")
for i, t in enumerate(TIPOS, 1): lists.cell(row=i, column=1, value=t)
for i, t in enumerate(["Pix", "Cartão", "Dinheiro", "Boleto", "Transferência", "Outro"], 1): lists.cell(row=i, column=2, value=t)
lists.sheet_state = "hidden"
N = 1000
dv1 = DataValidation(type="list", formula1=f"=Listas!$A$1:$A${len(TIPOS)}", allow_blank=True); lc.add_data_validation(dv1); dv1.add(f"C2:C{N+1}")
dv2 = DataValidation(type="list", formula1="=Listas!$B$1:$B$6", allow_blank=True); lc.add_data_validation(dv2); dv2.add(f"D2:D{N+1}")
ex = [date(2027, 1, 5), "Ex.: bolo de aniversário para cliente", "Venda de mercadoria", "Pix", 180]
for r in range(2, N + 2):
    for col in range(1, 6):
        c = lc.cell(row=r, column=col); c.fill = inp; c.border = box; c.font = blue
    lc.cell(row=r, column=1).number_format = "DD/MM/YYYY"
    lc.cell(row=r, column=5).number_format = BRL
    lc.cell(row=r, column=6, value=f'=IF(C{r}="","",IF(OR(C{r}="{TIPOS[0]}",C{r}="{TIPOS[1]}"),"Sim","Não"))').font = norm
    g = lc.cell(row=r, column=7, value=f'=IF(C{r}="{TIPOS[0]}",E{r},0)'); g.number_format = BRL
    s = lc.cell(row=r, column=8, value=f'=IF(C{r}="{TIPOS[1]}",E{r},0)'); s.number_format = BRL
    m = lc.cell(row=r, column=9, value=f'=IF(A{r}="","",MONTH(A{r}))')
for col, v in enumerate(ex, 1): lc.cell(row=2, column=col, value=v)
lc["B2"].comment = Comment("Linha de exemplo: apague ou escreva por cima.", "Kit MEI 2027")
lc["C1"].comment = Comment("Pix de amigo, parente ou da sua conta pessoal NÃO é faturamento. Só conta o que veio de venda ou serviço.", "Kit MEI 2027")
for col, w in zip("ABCDEFGHI", [12, 40, 42, 20, 14, 14, 18, 14, 6]): lc.column_dimensions[col].width = w
lc.freeze_panes = "A2"
lc.conditional_formatting.add(f"F2:F{N+1}", CellIsRule(operator="equal", formula=['"Não"'], font=Font(name=F, color="9C0006")))

# ---------- Painel ----------
p = wb.create_sheet("Painel", 1)
p["A1"] = "Painel do MEI"; p["A1"].font = title
p["A2"] = "=\"Ano de controle: \"&'Configuração'!B4"
K = [
    ("Faturado no ano (R$)", f"=SUM('Lançamentos'!G2:H{N+1})", BRL),
    ("Comércio/Indústria (R$)", f"=SUM('Lançamentos'!G2:G{N+1})", BRL),
    ("Serviços (R$)", f"=SUM('Lançamentos'!H2:H{N+1})", BRL),
    ("Teto que vale para você (R$)", "='Configuração'!B11", BRL),
    ("Quanto ainda cabe no teto (R$)", "=MAX(0,B7-B4)", BRL),
    ("% do teto já usado", "=IF(B7=0,0,B4/B7)", PCT),
    ("Média por mês com faturamento (R$)", "=IF(COUNTIF(D16:D27,\">0\")=0,0,B4/COUNTIF(D16:D27,\">0\"))", BRL),
    ("Projeção para o ano, no ritmo atual (R$)", "=B10*12", BRL),
    ("Situação", "=IF(B4>'Configuração'!B12,\"PASSOU DA TOLERÂNCIA: procure um contador já\",IF(B4>B7,\"PASSOU DO TETO: ainda na tolerância de 20%, procure um contador\",IF(B9>='Configuração'!B9,\"ATENÇÃO: perto do teto\",IF(B11>B7,\"ATENÇÃO: no ritmo atual você passa do teto\",\"OK\"))))", None),
]
for i, (a, f, fmt) in enumerate(K, 4):
    p.cell(row=i, column=1, value=a).font = bold
    c = p.cell(row=i, column=2, value=f); c.font = bold; c.border = box
    if fmt: c.number_format = fmt
p["B12"].alignment = Alignment(wrap_text=True)
p.conditional_formatting.add("B12", FormulaRule(formula=['LEFT(B12,2)="OK"'], fill=PatternFill("solid", fgColor="C6EFCE")))
p.conditional_formatting.add("B12", FormulaRule(formula=['LEFT(B12,7)="ATENÇÃO"'], fill=PatternFill("solid", fgColor="FFEB9C")))
p.conditional_formatting.add("B12", FormulaRule(formula=['LEFT(B12,5)="PASSO"'], fill=PatternFill("solid", fgColor="FFC7CE")))
header(p, 15, ["Mês", "Comércio/Indústria (R$)", "Serviços (R$)", "Total do mês (R$)", "Despesas (R$)", "Lucro estimado (R$)", "Acumulado (R$)", "% do teto", "Teto (R$)"])
MESES = ["Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho", "Julho", "Agosto", "Setembro", "Outubro", "Novembro", "Dezembro"]
for i, mname in enumerate(MESES):
    r = 16 + i; m = i + 1
    p.cell(row=r, column=1, value=mname).font = norm
    p.cell(row=r, column=2, value=f"=SUMIFS('Lançamentos'!$G$2:$G${N+1},'Lançamentos'!$I$2:$I${N+1},{m})").number_format = BRL
    p.cell(row=r, column=3, value=f"=SUMIFS('Lançamentos'!$H$2:$H${N+1},'Lançamentos'!$I$2:$I${N+1},{m})").number_format = BRL
    p.cell(row=r, column=4, value=f"=B{r}+C{r}").number_format = BRL
    p.cell(row=r, column=5, value=f"=SUMIFS(Despesas!$D$2:$D${N+1},Despesas!$E$2:$E${N+1},{m})").number_format = BRL
    p.cell(row=r, column=6, value=f"=D{r}-E{r}").number_format = BRL
    p.cell(row=r, column=7, value=f"=SUM($D$16:D{r})").number_format = BRL
    p.cell(row=r, column=8, value=f"=IF($B$7=0,0,G{r}/$B$7)").number_format = PCT
    p.cell(row=r, column=9, value="=$B$7").number_format = BRL
p["A28"] = "Total"; p["A28"].font = bold
for col in "BCDEF":
    p[f"{col}28"] = f"=SUM({col}16:{col}27)"; p[f"{col}28"].number_format = BRL; p[f"{col}28"].font = bold
p.column_dimensions["A"].width = 42; p.column_dimensions["B"].width = 34
for col in "CDEFGHI": p.column_dimensions[col].width = 17
p["D4"] = "Despesas do ano (R$)"; p["D4"].font = bold
p["E4"] = f"=SUM(Despesas!D2:D{N+1})"; p["E4"].number_format = BRL; p["E4"].font = bold; p["E4"].border = box
p["D5"] = "Lucro estimado do ano (R$)"; p["D5"].font = bold
p["E5"] = "=B4-E4"; p["E5"].number_format = BRL; p["E5"].font = bold; p["E5"].border = box
p["D6"] = "Margem de lucro"; p["D6"].font = bold
p["E6"] = "=IF(B4=0,0,E5/B4)"; p["E6"].number_format = PCT; p["E6"].font = bold; p["E6"].border = box
p["D7"] = "Lucro = faturamento − despesas do negócio. É o que sobra para você."
p["D7"].font = Font(name=F, italic=True, color="666666")
from openpyxl.chart import LineChart, Reference
ch = LineChart(); ch.title = "Faturamento acumulado x teto"; ch.height = 8; ch.width = 18
ch.y_axis.title = "R$"; ch.x_axis.title = None
ch.add_data(Reference(p, min_col=7, min_row=15, max_row=27), titles_from_data=True)
ch.add_data(Reference(p, min_col=9, min_row=15, max_row=27), titles_from_data=True)
ch.set_categories(Reference(p, min_col=1, min_row=16, max_row=27))
ch.series[0].graphicalProperties.line.solidFill = AZUL; ch.series[0].graphicalProperties.line.width = 32000
ch.series[1].graphicalProperties.line.solidFill = "C00000"; ch.series[1].graphicalProperties.line.dashStyle = "dash"
ch.roundedCorners = False; ch.legend.position = "b"; ch.legend.overlay = False; ch.title.overlay = False
ch.x_axis.delete = False; ch.y_axis.delete = False; ch.y_axis.number_format = 'R$ #,##0'
p.add_chart(ch, "A31")

# ---------- Despesas ----------
de = wb.create_sheet("Despesas")
header(de, 1, ["Data", "Descrição", "Categoria", "Valor (R$)", "Mês"])
CATS = ["Matéria-prima / mercadoria", "DAS do MEI", "Aluguel / espaço", "Internet / telefone", "Transporte / combustível", "Taxas (maquininha, plataforma)", "Embalagens", "Anúncios / divulgação", "Equipamentos / ferramentas", "Outros"]
for i, t in enumerate(CATS, 1): lists.cell(row=i, column=3, value=t)
dvc = DataValidation(type="list", formula1=f"=Listas!$C$1:$C${len(CATS)}", allow_blank=True); de.add_data_validation(dvc); dvc.add(f"C2:C{N+1}")
for r in range(2, N + 2):
    for col in range(1, 5):
        c = de.cell(row=r, column=col); c.fill = inp; c.border = box; c.font = blue
    de.cell(row=r, column=1).number_format = "DD/MM/YYYY"
    de.cell(row=r, column=4).number_format = BRL
    de.cell(row=r, column=5, value=f'=IF(A{r}="","",MONTH(A{r}))')
for col, v in enumerate([date(2027, 1, 8), "Ex.: farinha, ovos e embalagens", "Matéria-prima / mercadoria", 45], 1): de.cell(row=2, column=col, value=v)
de["B2"].comment = Comment("Linha de exemplo: apague ou escreva por cima.", "Kit MEI 2027")
de["A1"].comment = Comment("Lance só gastos do NEGÓCIO. Gastos pessoais ficam fora.", "Kit MEI 2027")
for col, w in zip("ABCDE", [12, 40, 32, 14, 6]): de.column_dimensions[col].width = w
de.freeze_panes = "A2"

# ---------- Calendário ----------
ca = wb.create_sheet("Calendário")
ca["A1"] = "Calendário de obrigações 2027"; ca["A1"].font = title
ca["A2"] = "DAS vence todo dia 20 (mês seguinte ao de referência). Confira a data no app MEI se cair em fim de semana ou feriado."
header(ca, 4, ["Obrigação", "Referência", "Vencimento", "Paguei? (Sim/Não)", "Data do pagamento", "Status", "Por que importa"])
dvsn = DataValidation(type="list", formula1='"Sim,Não"', allow_blank=True); ca.add_data_validation(dvsn)
ref_meses = [(2026, 12)] + [(2027, m) for m in range(1, 12)]
for i, (y, m) in enumerate(ref_meses):
    r = 5 + i
    venc_y, venc_m = (y, m + 1) if m < 12 else (y + 1, 1)
    ca.cell(row=r, column=1, value="DAS mensal")
    ca.cell(row=r, column=2, value=f"{m:02d}/{y}")
    c = ca.cell(row=r, column=3, value=date(venc_y, venc_m, 20)); c.number_format = "DD/MM/YYYY"
    for col in (4, 5):
        x = ca.cell(row=r, column=col); x.fill = inp; x.border = box; x.font = blue
    ca.cell(row=r, column=5).number_format = "DD/MM/YYYY"
    dvsn.add(f"D{r}")
    ca.cell(row=r, column=6, value=f'=IF(D{r}="Sim",IF(AND(E{r}<>"",E{r}>C{r}),"Pago com atraso","Pago"),IF(TODAY()>C{r},"ATRASADO","A pagar"))')
    ca.cell(row=r, column=7, value="Perdão LC 238/2026: fontes indicam manter os DAS de 2027 em dia (jan–jul)." if y == 2027 and m <= 7 else "Evita multa e juros e mantém o CNPJ regular.")
r = 5 + len(ref_meses)
ca.cell(row=r, column=1, value="DASN-SIMEI (declaração anual de 2026)")
ca.cell(row=r, column=2, value="Ano 2026")
c = ca.cell(row=r, column=3, value=date(2027, 5, 31)); c.number_format = "DD/MM/YYYY"
for col in (4, 5):
    x = ca.cell(row=r, column=col); x.fill = inp; x.border = box; x.font = blue
ca.cell(row=r, column=5).number_format = "DD/MM/YYYY"; dvsn.add(f"D{r}")
ca.cell(row=r, column=6, value=f'=IF(D{r}="Sim","Entregue",IF(TODAY()>C{r},"ATRASADA","A entregar"))')
ca.cell(row=r, column=7, value="Atraso gera multa. Use a aba Resumo DASN (com o ano 2026 na Configuração).")
ca.conditional_formatting.add(f"F5:F{r}", FormulaRule(formula=['LEFT(F5,6)="ATRASA"'], fill=PatternFill("solid", fgColor="FFC7CE")))
ca.conditional_formatting.add(f"F5:F{r}", FormulaRule(formula=['OR(F5="Pago",F5="Entregue")'], fill=PatternFill("solid", fgColor="C6EFCE")))
for col, w in zip("ABCDEFG", [38, 12, 13, 17, 18, 18, 80]): ca.column_dimensions[col].width = w

# ---------- Resumo DASN ----------
d = wb.create_sheet("Resumo DASN")
d["A1"] = "Resumo para a Declaração Anual (DASN-SIMEI)"; d["A1"].font = title
d["A2"] = "=\"Ano declarado: \"&'Configuração'!B4&\"  —  entregue até 31/05 do ano seguinte\""
dd = [
    ("Receita bruta total do ano (R$)", "=Painel!B4"),
    ("Dessa receita: comércio, indústria e transporte (R$)", "=Painel!B5"),
    ("Dessa receita: prestação de serviços (R$)", "=Painel!B6"),
]
for i, (a, f) in enumerate(dd, 4):
    d.cell(row=i, column=1, value=a).font = bold
    c = d.cell(row=i, column=2, value=f); c.number_format = BRL; c.font = bold; c.border = box
d["A8"] = "Teve empregado no ano? (Sim/Não)"; d["A8"].font = bold
d["B8"].fill = inp; d["B8"].border = box; d["B8"].font = blue
dv3 = DataValidation(type="list", formula1='"Sim,Não"', allow_blank=True); d.add_data_validation(dv3); dv3.add("B8")
d["A10"] = "Ficou acima do teto?"; d["A10"].font = bold
d["B10"] = "=IF(B4>'Configuração'!B11,\"Sim: não entregue a DASN sem falar com um contador\",\"Não\")"
d["A12"] = "Os nomes dos campos podem mudar no site da Receita. Confira no Portal do Empreendedor antes de enviar."
d.column_dimensions["A"].width = 55; d.column_dimensions["B"].width = 50

# ---------- Checklist Perdão ----------
ck = wb.create_sheet("Checklist Perdão")
ck["A1"] = "Checklist: será que eu entro no perdão de dívidas? (LC 238/2026)"; ck["A1"].font = title
ck["A2"] = "Responda Sim ou Não. Isto é uma triagem, não uma garantia: a regulamentação ainda pode mudar detalhes."
header(ck, 4, ["Pergunta", "Resposta", "O que significa"])
Q = [
    ("Minha dívida é com a União (DAS do MEI / tributos federais)?", "Sim", "O perdão cobre débitos federais. ICMS, ISS, bancos e fornecedores ficam de fora."),
    ("A dívida é de competência até 13/10/2026?", "Sim", "Dívidas posteriores a essa data não entram, segundo as fontes."),
    ("Vou pagar em dia os DAS de 2027 (pelo menos de janeiro a julho)?", "Sim", "As fontes indicam que manter os pagamentos em dia é condição para manter o benefício."),
    ("Tenho ação judicial discutindo essa dívida?", "Não", "Se tiver, pode ser exigida a desistência da ação. Fale com um advogado ou contador."),
    ("Já paguei a dívida antes?", "Não", "A lei não prevê devolução do que já foi pago."),
]
dv4 = DataValidation(type="list", formula1='"Sim,Não"', allow_blank=True); ck.add_data_validation(dv4)
for i, (q, ideal, sig) in enumerate(Q, 5):
    ck.cell(row=i, column=1, value=q)
    c = ck.cell(row=i, column=2); c.fill = inp; c.border = box; c.font = blue; dv4.add(f"B{i}")
    ck.cell(row=i, column=3, value=sig)
    ck.cell(row=i, column=4, value=ideal).font = Font(name=F, color="FFFFFF")
ck["A11"] = "Resultado"; ck["A11"].font = bold
ck["B11"] = '=IF(COUNTA(B5:B9)<5,"Responda todas as perguntas",IF(SUMPRODUCT(--(B5:B9=D5:D9))=5,"Você PROVAVELMENTE se encaixa. Confira no app MEI / PGFN em 2027.","Você pode NÃO se encaixar em algum ponto. Veja a coluna ao lado e confirme com um contador."))'
ck["B11"].alignment = Alignment(wrap_text=True); ck["B11"].font = bold
ck["A13"] = "Fontes: Agência Brasil (21/10/2026), Folha PE, FDR. Pontos ainda em aberto: forma de adesão (automática ou por pedido)."
ck.column_dimensions["A"].width = 62; ck.column_dimensions["B"].width = 45; ck.column_dimensions["C"].width = 85; ck.column_dimensions["D"].hidden = True

for wsx in wb.worksheets:
    for row in wsx.iter_rows():
        for c in row:
            if c.font is None or c.font.name != F:
                c.font = Font(name=F, bold=c.font.bold if c.font else False, color=c.font.color if c.font else None, size=c.font.size if c.font else 11)
order = ["Como usar","Painel","Configuração","Lançamentos","Despesas","Calendário","Resumo DASN","Checklist Perdão","Listas"]
wb._sheets = [wb[n] for n in order]
wb.active = 0
wb.save(out)
print("ok")
