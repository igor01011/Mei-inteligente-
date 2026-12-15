#!/usr/bin/env python3
"""Checador de qualidade de um site estático (index.html).

Uso: python3 checar_site.py caminho/index.html

Mostra ERROS (corrigir antes de entregar), AVISOS (avaliar) e um resumo.
Só usa a biblioteca padrão do Python.
"""
import os
import re
import sys
from html.parser import HTMLParser


class Coletor(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.html_lang = None
        self.metas = {}
        self.title = ""
        self._in_title = False
        self.headings = []  # (nivel, texto)
        self._heading = None
        self.imgs = []
        self.links = []  # (href, texto)
        self._link = None
        self.buttons = 0
        self.forms = []
        self.inputs = 0
        self.has_canonical = False
        self.has_icon = False
        self.jsonld = False
        self._in_script_type = None
        self.scripts_ext = []
        self.stylesheets_ext = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.html_lang = a.get("lang")
        elif tag == "meta":
            key = a.get("name") or a.get("property")
            if key:
                self.metas[key.lower()] = a.get("content", "")
        elif tag == "title":
            self._in_title = True
        elif re.fullmatch(r"h[1-6]", tag):
            self._heading = [int(tag[1]), ""]
        elif tag == "img":
            self.imgs.append(a)
        elif tag == "a":
            self._link = [a.get("href"), "", a]
        elif tag == "button":
            self.buttons += 1
        elif tag == "form":
            self.forms.append(a)
        elif tag in ("input", "textarea", "select"):
            if a.get("type") not in ("hidden", "submit", "checkbox"):
                self.inputs += 1
        elif tag == "link":
            rel = (a.get("rel") or "").lower()
            if "canonical" in rel:
                self.has_canonical = True
            if "icon" in rel:
                self.has_icon = True
            if "stylesheet" in rel and (a.get("href") or "").startswith("http"):
                self.stylesheets_ext.append(a.get("href"))
        elif tag == "script":
            if a.get("type") == "application/ld+json":
                self.jsonld = True
            if a.get("src", "").startswith("http"):
                self.scripts_ext.append(a["src"])

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        elif self._heading and tag == f"h{self._heading[0]}":
            self.headings.append((self._heading[0], " ".join(self._heading[1].split())))
            self._heading = None
        elif tag == "a" and self._link:
            self.links.append(self._link)
            self._link = None

    def handle_data(self, data):
        if self._in_title:
            self.title += data
        if self._heading:
            self._heading[1] += data
        if self._link:
            self._link[1] += data


def luminancia(hexcor):
    h = hexcor.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))

    def ch(c):
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4

    return 0.2126 * ch(r) + 0.7152 * ch(g) + 0.0722 * ch(b)


def contraste(c1, c2):
    l1, l2 = sorted((luminancia(c1), luminancia(c2)), reverse=True)
    return (l1 + 0.05) / (l2 + 0.05)


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    caminho = sys.argv[1]
    src = open(caminho, encoding="utf-8").read()
    p = Coletor()
    p.feed(src)

    erros, avisos = [], []

    if not src.lstrip().lower().startswith("<!doctype html>"):
        erros.append("Falta <!DOCTYPE html> no início.")
    if not p.html_lang:
        erros.append('Falta lang no <html> (use lang="pt-BR").')
    if "viewport" not in p.metas:
        erros.append("Falta <meta name=viewport> — o site quebra no celular.")
    t = p.title.strip()
    if not t:
        erros.append("Falta <title>.")
    elif len(t) > 65:
        avisos.append(f"<title> com {len(t)} caracteres (ideal até ~60).")
    d = p.metas.get("description", "")
    if not d:
        erros.append("Falta meta description.")
    elif not 70 <= len(d) <= 160:
        avisos.append(f"Meta description com {len(d)} caracteres (ideal 70–155).")
    for og in ("og:title", "og:description"):
        if og not in p.metas:
            avisos.append(f"Falta {og} (prévia bonita no WhatsApp/Instagram).")
    if "og:image" not in p.metas:
        avisos.append("Falta og:image 1200×630 (link compartilhado fica sem imagem).")
    if not p.has_icon:
        avisos.append("Falta favicon (<link rel=icon>).")
    if not p.has_canonical:
        avisos.append("Sem <link rel=canonical> — adicione quando souber o domínio final.")

    h1s = [h for h in p.headings if h[0] == 1]
    if len(h1s) != 1:
        erros.append(f"A página tem {len(h1s)} <h1>; deve ter exatamente 1.")
    ant = 0
    for nivel, texto in p.headings:
        if ant and nivel > ant + 1:
            avisos.append(f'Título pula de h{ant} para h{nivel}: "{texto[:50]}".')
        ant = nivel

    for img in p.imgs:
        if "alt" not in img:
            erros.append(f"Imagem sem alt: {img.get('src', '?')[:60]}")
        if not (img.get("width") and img.get("height")) and "data:" not in img.get("src", ""):
            avisos.append(f"Imagem sem width/height (causa pulo de layout): {img.get('src', '?')[:60]}")
    abaixo = p.imgs[2:]
    sem_lazy = [i for i in abaixo if i.get("loading") != "lazy"]
    if sem_lazy:
        avisos.append(f"{len(sem_lazy)} imagem(ns) abaixo da dobra sem loading=\"lazy\".")

    ids = set(re.findall(r'\sid="([^"]+)"', src))
    acoes = 0
    for href, texto, attrs in p.links:
        if href is None or href.strip() in ("", "#"):
            erros.append(f'Link vazio: "{" ".join(texto.split())[:40]}"')
            continue
        if href.startswith("#") and href[1:] not in ids:
            erros.append(f"Âncora aponta para id inexistente: {href}")
        if attrs.get("target") == "_blank" and "noopener" not in (attrs.get("rel") or ""):
            avisos.append(f'target=_blank sem rel="noopener": {href[:50]}')
        if re.search(r"wa\.me|whatsapp|kiwify|hotmart|pay\.|checkout|tel:|mailto:", href) or "btn" in (attrs.get("class") or ""):
            acoes += 1
        if "wa.me/" in href and not re.search(r"wa\.me/\d{10,13}", href):
            avisos.append(f"Link de WhatsApp sem número completo com 55+DDD: {href[:60]}")
    if acoes == 0 and p.buttons == 0 and not p.forms:
        erros.append("Nenhum botão de ação (checkout, WhatsApp, formulário) encontrado.")

    if p.forms and p.inputs > 4:
        avisos.append(f"Formulário com {p.inputs} campos — cada campo extra derruba a conversão no celular.")
    if p.forms and not re.search(r"privacidade|LGPD|dados", src, re.I):
        avisos.append("Formulário sem menção à privacidade/LGPD.")

    # Contraste dos tokens CSS mais comuns
    tokens = dict(re.findall(r"--([\w-]+)\s*:\s*(#[0-9a-fA-F]{3,6})\b", src))
    pares = [("text", "bg", 4.5), ("text-soft", "bg", 4.5), ("accent-text", "accent", 4.5),
             ("text-soft", "bg-alt", 4.5), ("text-on-dark", "bg-dark", 4.5), ("accent", "bg", 3.0)]
    for fg, bg, minimo in pares:
        if fg in tokens and bg in tokens:
            c = contraste(tokens[fg], tokens[bg])
            if c < minimo:
                erros.append(f"Contraste baixo --{fg} sobre --{bg}: {c:.2f}:1 (mínimo {minimo}:1).")

    kb = os.path.getsize(caminho) / 1024
    if kb > 150:
        avisos.append(f"HTML com {kb:.0f} KB (ideal < 100 KB). Imagens em base64? Tire para arquivos.")
    if len(p.scripts_ext) > 2:
        avisos.append(f"{len(p.scripts_ext)} scripts externos — cada um piora a velocidade (INP/LCP).")
    fontes = [s for s in p.stylesheets_ext if "fonts.googleapis" in s]
    if fontes and "display=swap" not in " ".join(fontes):
        avisos.append("Google Fonts sem display=swap.")

    pend = re.findall(r"PREENCHER[^<\"\n]{0,40}", src)
    if pend:
        avisos.append(f"{len(pend)} ponto(s) marcados PREENCHER — liste-os para o usuário.")
    if re.search(r"lorem ipsum", src, re.I):
        erros.append("Texto 'lorem ipsum' esquecido.")

    print(f"Checagem de {caminho}\n")
    print(f"title: {t!r}")
    print(f"h1: {h1s[0][1]!r}" if h1s else "h1: —")
    print(f"títulos: {len(p.headings)} · imagens: {len(p.imgs)} · links de ação: {acoes} · "
          f"formulários: {len(p.forms)} · JSON-LD: {'sim' if p.jsonld else 'não'} · {kb:.0f} KB\n")
    for e in erros:
        print(f"ERRO   {e}")
    for a in avisos:
        print(f"AVISO  {a}")
    if not erros and not avisos:
        print("Tudo certo.")
    print(f"\n{len(erros)} erro(s), {len(avisos)} aviso(s).")
    sys.exit(1 if erros else 0)


if __name__ == "__main__":
    main()
