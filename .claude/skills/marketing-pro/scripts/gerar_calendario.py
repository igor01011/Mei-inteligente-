#!/usr/bin/env python3
"""Gera esqueleto de calendário editorial em CSV, com datas comemorativas comerciais do Brasil.

Uso:
  gerar_calendario.py --inicio 2027-01-04 --dias 30 --canais instagram,tiktok,linkedin \
      --frequencia instagram=5,tiktok=7,linkedin=3 --pilares "Educação,Prova social,Bastidores,Oferta" \
      --saida calendario.csv
Frequência = posts por semana por canal. Pilares são distribuídos em rodízio.
"""
import argparse
import csv
import datetime as dt
import itertools

# Datas fixas (MM-DD). Datas móveis (Dia das Mães, Pais, Black Friday, Páscoa, Carnaval) são calculadas.
FIXAS = {
    "01-01": "Ano Novo", "03-08": "Dia Internacional da Mulher", "03-15": "Dia do Consumidor",
    "04-21": "Tiradentes", "05-01": "Dia do Trabalho", "06-12": "Dia dos Namorados",
    "09-07": "Independência", "09-15": "Dia do Cliente", "10-12": "Dia das Crianças",
    "11-02": "Finados", "11-15": "Proclamação da República", "11-20": "Consciência Negra",
    "12-25": "Natal", "12-31": "Réveillon",
}
DIAS_PADRAO = {  # melhores dias por canal (0=seg). Ajuste com dados reais da conta.
    "instagram": [0, 1, 2, 3, 4, 5, 6], "tiktok": [0, 1, 2, 3, 4, 5, 6],
    "linkedin": [1, 2, 3, 0, 4], "youtube": [3, 5, 1], "email": [1, 3, 0], "blog": [1, 3, 0],
}
FORMATOS = {"instagram": ["Reels", "Carrossel", "Reels", "Stories", "Foto/estático"],
            "tiktok": ["Vídeo curto"], "linkedin": ["Texto + imagem", "Carrossel PDF", "Texto"],
            "youtube": ["Vídeo longo", "Shorts"], "email": ["Newsletter"], "blog": ["Artigo SEO"]}


def pascoa(y):
    a, b, c = y % 19, y // 100, y % 100
    d, e = b // 4, b % 4
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = c // 4, c % 4
    l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451
    return dt.date(y, (h + l - 7 * m + 114) // 31, ((h + l - 7 * m + 114) % 31) + 1)


def nth_dom(y, mes, n):
    d = dt.date(y, mes, 1)
    d += dt.timedelta(days=(6 - d.weekday()) % 7)
    return d + dt.timedelta(weeks=n - 1)


def datas_ano(y):
    out = {dt.date(y, int(k[:2]), int(k[3:])): v for k, v in FIXAS.items()}
    p = pascoa(y)
    out[p] = "Páscoa"
    out[p - dt.timedelta(days=47)] = "Carnaval"
    out[nth_dom(y, 5, 2)] = "Dia das Mães"
    out[nth_dom(y, 8, 2)] = "Dia dos Pais"
    quintas = [dt.date(y, 11, d) for d in range(1, 31) if dt.date(y, 11, d).weekday() == 3]
    bf = quintas[3] + dt.timedelta(days=1)  # sexta após a 4ª quinta de novembro
    out[bf] = "Black Friday"
    out[bf + dt.timedelta(days=3)] = "Cyber Monday"
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--inicio", default=dt.date.today().isoformat())
    ap.add_argument("--dias", type=int, default=30)
    ap.add_argument("--canais", default="instagram")
    ap.add_argument("--frequencia", default="")
    ap.add_argument("--pilares", default="Educação,Prova social,Bastidores,Oferta,Entretenimento")
    ap.add_argument("--saida", default="calendario.csv")
    a = ap.parse_args()

    ini = dt.date.fromisoformat(a.inicio)
    fim = ini + dt.timedelta(days=a.dias - 1)
    canais = [c.strip().lower() for c in a.canais.split(",")]
    freq = {k: int(v) for k, v in (x.split("=") for x in a.frequencia.split(",") if x)}
    pil = itertools.cycle([p.strip() for p in a.pilares.split(",")])
    especiais = {}
    for y in {ini.year, fim.year}:
        especiais.update(datas_ano(y))

    linhas = []
    for c in canais:
        dias_sem = DIAS_PADRAO.get(c, [0, 2, 4])[: freq.get(c, 3)]
        fmt = itertools.cycle(FORMATOS.get(c, ["Post"]))
        d = ini
        while d <= fim:
            if d.weekday() in dias_sem:
                linhas.append([d.isoformat(), ["seg", "ter", "qua", "qui", "sex", "sáb", "dom"][d.weekday()],
                               c, next(fmt), next(pil), especiais.get(d, ""), "", "", "", "rascunho"])
            d += dt.timedelta(days=1)
    # Datas comemorativas próximas (até 7 dias antes) como alerta de planejamento
    for d, nome in especiais.items():
        if ini <= d <= fim:
            linhas.append([(d - dt.timedelta(days=7)).isoformat(), "", "planejamento", "-", "-",
                           f"Preparar campanha: {nome} ({d.isoformat()})", "", "", "", "tarefa"])
    linhas.sort()
    with open(a.saida, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["data", "dia", "canal", "formato", "pilar", "data_especial", "tema", "gancho/headline",
                    "cta", "status"])
        w.writerows(linhas)
    print(f"{len(linhas)} linhas → {a.saida}")


if __name__ == "__main__":
    main()
