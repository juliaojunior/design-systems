#!/usr/bin/env python3
"""Gera, a partir dos arquivos baixados, tudo o que é próprio desta biblioteca:

  index.json                      índice completo, para ferramentas
  INDICE.md                       índice compacto, para uma IA ler de uma vez
  design-systems/<id>/FICHA.md    ficha de cada sistema, em texto simples
  index.html                      a galeria, na raiz do repositório
  assets/js/galeria.js            o script da galeria, com os caminhos da raiz

Uso, na raiz do repositório:  python3 ferramentas/gerar.py
(ou: python3 gerar.py CAMINHO_DA_RAIZ)

Só usa a biblioteca padrão do Python. Pode rodar quantas vezes quiser: os
arquivos gerados são reescritos, os baixados não são tocados.
"""
import json
import os
import re
import sys

RAIZ = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORIGEM = "https://packs.squads.sh/masterpiece-web-studio/"

MODO = {"light": "claro", "dark": "escuro"}
COLECAO = {"style": "estilo autoral", "brand": "estilo de marca"}
MATERIAL = {
    "flat": ("Plano", "superfícies chapadas, separadas por fio e sombra leve"),
    "paper": ("Papel", "cartões como folhas: textura discreta, sombra curta, borda fina"),
    "glass": ("Vidro fosco", "desfoque do que está atrás; vira sólido com transparência reduzida"),
    "liquid-glass": ("Vidro líquido", "desfoque, brilho no topo e borda que dobra a luz"),
    "relief": ("Relevo", "superfícies que saltam ou afundam, iluminadas por uma luz só"),
    "clay": ("Massinha", "volumes macios, com sombras internas"),
    "cell": ("Grade de caracteres", "tudo alinhado a uma grade, como um terminal"),
    "brutal": ("Brutalista", "bordas grossas, sombra dura deslocada, nada de desfoque"),
}
MOVIMENTO = {"still": "Parado", "calm": "Calmo", "crisp": "Preciso", "springy": "Elástico", "cinematic": "Cinematográfico"}
DESTAQUE = {"italic": "Itálico", "accent": "Cor de destaque", "highlight": "Marca-texto", "underline": "Sublinhado",
            "outline": "Contorno", "glow": "Brilho", "gradient": "Degradê", "none": "Sem destaque"}
PAPEIS_COR = [
    ("background", "Fundo da página"), ("surface", "Cartões e painéis"), ("surface-2", "Segundo degrau: selos, faixas"),
    ("text", "Títulos e corpo"), ("text-muted", "Legendas, ajuda, metadados"), ("accent", "Botão principal: uma ação por área"),
    ("on-accent", "Rótulo sobre o accent"), ("accent-text", "Links e destaque em texto"), ("focus", "Anel de foco do teclado"),
    ("line", "Fios e divisores"), ("line-strong", "Bordas de campos e controles"), ("success", "Sucesso"), ("danger", "Erro"),
    ("warning", "Atenção"), ("info", "Informação"),
    ("data-1", "Gráficos: série 1"), ("data-2", "Gráficos: série 2"), ("data-3", "Gráficos: série 3"),
    ("data-4", "Gráficos: série 4"), ("data-5", "Gráficos: série 5"),
]
PAPEIS_TIPO = [("display", "Display"), ("headline", "Título de seção"), ("title", "Título"), ("body", "Corpo"),
               ("body-sm", "Corpo pequeno"), ("label", "Rótulo"), ("mono", "Mono")]
COMPONENTES = [("button-primary", "Botão principal"), ("button-secondary", "Botão secundário"), ("card", "Cartão"),
               ("input", "Campo"), ("badge", "Selo"), ("nav", "Navegação")]


def caminho(*partes):
    return os.path.join(RAIZ, *partes)


def ler(*partes):
    with open(caminho(*partes), encoding="utf-8") as arquivo:
        return arquivo.read()


def escrever(texto, *partes):
    destino = caminho(*partes)
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    with open(destino, "w", encoding="utf-8", newline="\n") as arquivo:
        arquivo.write(texto)


def objeto_js(texto, nome):
    """Lê o objeto JSON atribuído a window.<nome> em um arquivo .js gerado."""
    inicio = texto.index("{", texto.index(nome))
    return json.loads(texto[inicio:texto.rindex("}") + 1])


def celula(valor):
    """Texto seguro para uma célula de tabela Markdown."""
    return str(valor).replace("|", "\\|").replace("\n", " ").strip()


def trocar(texto, antigo, novo, nome):
    if antigo not in texto:
        sys.exit("A galeria original mudou: não achei o trecho '%s'. Revise ferramentas/gerar.py." % nome)
    return texto.replace(antigo, novo)


# ---------------------------------------------------------------- dados

def carregar():
    catalogo = objeto_js(ler("assets", "js", "design-systems-catalogue.js"), "MasterpieceDesignSystems")
    sistemas = []
    for item in catalogo["systems"]:
        sid = item["id"]
        if not re.match(r"^[a-z0-9-]+$", sid):
            sys.exit("Id inesperado no catálogo: %r" % sid)
        guia = objeto_js(ler("design-systems", sid, "guide.js"), "MasterpieceStyleGuide")
        tokens = json.loads(ler("design-systems", sid, "tokens.json"))
        sistemas.append({"cat": item, "man": guia["manifest"], "prosa": guia["prose"], "vars": dict(guia["vars"]),
                         "alt": dict(guia["altVars"]), "descricao": tokens.get("$description", ""),
                         "motif": os.path.isfile(caminho("design-systems", sid, "motif.css"))})
    return catalogo, sistemas


def modos(cat):
    return MODO[cat["mode"]] + (" e " + MODO[cat["altMode"]] if cat["altMode"] else "")


# ---------------------------------------------------------------- index.json

def gerar_index_json(catalogo, sistemas):
    saida = {
        "nome": "Biblioteca de design systems",
        "origem": {"projeto": "Masterpiece Web Studio", "versao": catalogo["version"], "url": ORIGEM + "lab/design-systems.html"},
        "leia_primeiro": "LEIA-ME-IA.md",
        "total": len(sistemas),
        "familias": [{"id": f["id"], "label": f["label"], "count": f["count"]} for f in catalogo["families"]],
        "vocabulario": {
            "collection": {"style": "estilo autoral", "brand": "estilo de marca: usa só o visual, nunca o nome, o logotipo ou os slogans da marca"},
            "mode": MODO,
            "material": {k: "%s: %s" % v for k, v in MATERIAL.items()},
            "motion": MOVIMENTO,
            "emphasis": DESTAQUE,
        },
        "sistemas": [],
    }
    for s in sistemas:
        cat, man, prosa, sid = s["cat"], s["man"], s["prosa"], s["cat"]["id"]
        pasta = "design-systems/%s/" % sid
        saida["sistemas"].append({
            "id": sid, "name": cat["name"], "collection": cat["collection"], "brand": cat["brand"],
            "family": cat["family"], "familyLabel": cat["familyLabel"], "tags": man.get("tags", []),
            "pitch": cat["pitch"], "description": s["descricao"],
            "keywords": prosa.get("keywords", ""), "looksLike": prosa.get("looksLike", ""), "neverLooks": prosa.get("neverLooks", ""),
            "mode": cat["mode"], "altMode": cat["altMode"], "material": cat["material"], "motion": cat["motion"], "emphasis": cat["emphasis"],
            "fonts": [{"family": f["family"], "role": f["role"]} for f in man["fonts"]], "fontsHref": man.get("fontsHref"),
            "swatch": man["swatch"],
            "files": {
                "ficha": pasta + "FICHA.md", "tokensCss": pasta + "tokens.css", "tokensJson": pasta + "tokens.json",
                "guide": pasta + "guide.js", "motif": pasta + "motif.css" if s["motif"] else None,
                "preview": cat["preview"], "previewAlt": cat["previewAlt"], "guidePreview": cat["guide"], "guidePreviewAlt": cat["guideAlt"],
                "aoVivo": "design-systems/_specimen/styleguide.html?ds=%s&mode=%s" % (sid, cat["mode"]),
            },
        })
    escrever(json.dumps(saida, ensure_ascii=False, indent=1) + "\n", "index.json")


# ---------------------------------------------------------------- INDICE.md

def gerar_indice_md(catalogo, sistemas):
    linhas = [
        "# Índice da biblioteca de design systems", "",
        "%d sistemas, em %d famílias. Origem: Masterpiece Web Studio, versão %s." % (len(sistemas), len(catalogo["families"]), catalogo["version"]),
        "Como usar este índice: [LEIA-ME-IA.md](LEIA-ME-IA.md). Os mesmos dados, mais completos: [index.json](index.json).", "",
        "Cada sistema tem uma ficha em `design-systems/<id>/FICHA.md`.",
        "Coleção: **A** = estilo autoral; **M** = estilo de marca (usa só o visual, nunca o nome ou o logotipo da marca).", "",
    ]
    for familia in catalogo["families"]:
        do_grupo = [s for s in sistemas if s["cat"]["family"] == familia["id"]]
        linhas += ["## %s (%d)" % (familia["label"], len(do_grupo)), "",
                   "| id | Nome | Col. | Modos | Material | Fontes | Resumo | Tags |", "|---|---|---|---|---|---|---|---|"]
        for s in do_grupo:
            cat = s["cat"]
            linhas.append("| `%s` | %s | %s | %s | %s | %s | %s | %s |" % (
                cat["id"], celula(cat["name"]), "M" if cat["collection"] == "brand" else "A", modos(cat),
                MATERIAL[cat["material"]][0], celula(", ".join(cat["fonts"])), celula(cat["pitch"]),
                celula(", ".join(s["man"].get("tags", [])))))
        linhas.append("")
    escrever("\n".join(linhas), "INDICE.md")


# ---------------------------------------------------------------- FICHA.md

def tabela_cores(valores, prosa_cores):
    linhas = ["| Papel | Variável | Valor | Uso |", "|---|---|---|---|"]
    for papel, uso in PAPEIS_COR:
        valor = valores.get("--ds-" + papel)
        if valor:
            linhas.append("| %s | `--ds-%s` | `%s` | %s |" % (papel, papel, valor, celula(prosa_cores.get(papel, uso + "."))))
    return linhas


def gerar_ficha(s):
    cat, man, prosa, v, sid = s["cat"], s["man"], s["prosa"], s["vars"], s["cat"]["id"]
    marca = cat["collection"] == "brand"
    material = MATERIAL[cat["material"]]
    fontes = ["%s (%s; pesos %s%s)" % (f["family"], f["role"], ", ".join(str(p) for p in f["weights"]),
                                       "; itálico" if f.get("italic") else "") for f in man["fonts"]]
    L = ["# %s (`%s`)" % (cat["name"], sid), "", "> " + cat["pitch"], ""]
    if marca:
        L += ["**Estilo de marca.** Este sistema recria o visual da marca %s como referência. Use só o visual: "
              "nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca." % cat["brand"], ""]
    L += [
        "| | |", "|---|---|",
        "| Coleção | %s |" % (COLECAO[cat["collection"]] + (" (%s)" % cat["brand"] if marca else "")),
        "| Família | %s |" % cat["familyLabel"],
        "| Tags | %s |" % celula(", ".join(man.get("tags", []))),
        "| Modos | padrão %s%s |" % (MODO[cat["mode"]], "; alternativo " + MODO[cat["altMode"]] if cat["altMode"] else "; não tem modo alternativo"),
        "| Material | %s: %s |" % material,
        "| Movimento | %s |" % MOVIMENTO[cat["motion"]],
        "| Destaque nos títulos | %s |" % DESTAQUE[cat["emphasis"]],
        "| Fontes | %s |" % celula("; ".join(fontes)),
        "",
        "## Caráter", "", s["descricao"], "",
        "- **Palavras-chave:** %s" % prosa.get("keywords", ""),
        "- **Parece com:** %s" % prosa.get("looksLike", ""),
        "- **Nunca parece com:** %s" % prosa.get("neverLooks", ""),
        "",
        "## Cores, modo %s (padrão)" % MODO[cat["mode"]], "",
    ]
    L += tabela_cores(v, prosa.get("colors", {}))
    if cat["altMode"]:
        L += ["", "## Cores, modo %s (alternativo)" % MODO[cat["altMode"]], ""]
        L += tabela_cores(dict(v, **s["alt"]), {})
    L += ["", "## Tipografia", "", "| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |", "|---|---|---|---|---|---|---|"]
    for papel, nome in PAPEIS_TIPO:
        p = "--ds-%s-" % papel
        if p + "family" in v:
            L.append("| %s (`%s`) | %s | `%s` | %s | %s | %s | %s |" % (
                nome, papel, celula(v[p + "family"].split(",")[0].strip('"')), v.get(p + "size", ""), v.get(p + "weight", ""),
                v.get(p + "leading", ""), v.get(p + "tracking", ""), v.get(p + "case", "")))
    L += [
        "", "## Forma, espaço e movimento", "",
        "- **Raios:** sm `%s`, md `%s`, lg `%s`, pílula `%s`" % tuple(v.get("--ds-radius-" + k, "") for k in ("sm", "md", "lg", "pill")),
        "- **Borda:** `%s`" % v.get("--ds-border-width", ""),
        "- **Sombras:** elevada `%s`; sobreposição `%s`" % (v.get("--ds-shadow-raised", ""), v.get("--ds-shadow-overlay", "")),
        "- **Seção:** `%s` (no celular `%s`); largura máxima `%s`; margem lateral `%s`; vão entre cartões `%s`" % tuple(
            v.get("--ds-space-" + k, "") for k in ("section", "section-mobile", "container", "gutter", "gap")),
        "- **Curvas:** saída `%s`; entrada e saída `%s`" % (v.get("--ds-ease-out", ""), v.get("--ds-ease-in-out", "")),
        "- **Durações:** hover `%s`, toque `%s`, revelação `%s`, entrada `%s`, escalonamento `%s`" % tuple(
            v.get("--ds-dur-" + k, "") for k in ("hover", "press", "reveal", "entrance", "stagger")),
        "", "## Componentes-base", "", "| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |", "|---|---|---|---|---|---|",
    ]
    for comp, nome in COMPONENTES:
        p = "--ds-%s-" % comp
        extra = v.get(p + "border") or v.get(p + "shadow") or ""
        raio = v.get(p + "radius")
        L.append("| %s | `%s` | `%s` | %s | `%s` | %s |" % (nome, v.get(p + "bg", ""), v.get(p + "fg", ""), "`%s`" % raio if raio else "-",
                                                           v.get(p + "padding", ""), "`%s`" % extra if extra else "-"))
    L += ["", "## Faça", ""] + ["- " + x for x in prosa.get("dos", [])]
    L += ["", "## Não faça", ""] + ["- " + x for x in prosa.get("donts", [])]
    L += ["", "## Tom de voz", "", prosa.get("voice", ""), ""]
    L += [
        "## Como aplicar", "",
        "Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):", "",
        "```html",
        '<html data-mw-ds="%s" data-mw-mode="%s" data-mw-material="%s" data-mw-em="%s">' % (sid, cat["mode"], cat["material"], cat["emphasis"]),
        "```", "",
        "Arquivos deste sistema, nesta pasta:", "",
        "- `tokens.css`: as variáveis `--ds-*` (o essencial)",
        "- `tokens.json`: os mesmos tokens no formato W3C Design Tokens",
        "- `guide.js`: ficha completa, com os contrastes calculados",
    ]
    if s["motif"]:
        L.append("- `motif.css`: a assinatura visual do sistema (opcional)")
    L += ["- Fontes: <%s>" % man["fontsHref"], "",
          "Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=%s&mode=%s` (guia de estilo) e "
          "`design-systems/_specimen/index.html?ds=%s&mode=%s` (página de exemplo)." % (sid, cat["mode"], sid, cat["mode"]),
          "O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.", ""]
    if man.get("provenance"):
        L += ["## Procedência", ""]
        L += ["- %s (licença %s). Usado: %s" % (p.get("source", ""), p.get("licence", ""), p.get("used", "")) for p in man["provenance"]]
        L += ["", "Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.", ""]
    escrever("\n".join(L), "design-systems", sid, "FICHA.md")


# ---------------------------------------------------------------- galeria

CABECA = """<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8">
<!-- Gerado por ferramentas/gerar.py a partir de lab/design-systems.html (Masterpiece Web Studio, versão {versao}). Não edite: altere o gerador. -->
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#ffffff"><meta name="robots" content="noindex"><title>Biblioteca de design systems</title><meta name="description" content="{total} design systems para escolher e levar para um projeto, com índice e instruções para qualquer IA."><link rel="icon" href="assets/media/favicon.png"><link rel="stylesheet" href="assets/css/page.css"><link rel="stylesheet" href="assets/css/revision.css"><link rel="stylesheet" href="lab/catalogue.css"><link rel="stylesheet" href="assets/css/design-systems.css"><link rel="stylesheet" href="assets/css/my-website.css"><link rel="stylesheet" href="assets/css/galeria.css"><script defer src="assets/js/design-systems-catalogue.js"></script><script defer src="assets/js/my-website.js"></script><script defer src="assets/js/galeria.js"></script><script defer src="assets/js/escolha-ia.js"></script></head><body class="mw-page"><header class="catalogue-bar ds-bar"><a class="brand" href="./">biblioteca.</a><span class="catalogue-bar__links"><a href="INDICE.md">Índice</a><a href="LEIA-ME-IA.md">Instruções para IA</a></span></header><main class="wrap"><section class="ds-intro"><h1>Biblioteca de design systems</h1><div class="ds-intro__row"><p class="lead">Cada sistema traz os tokens, o guia de estilo com os componentes em todos os estados e uma página de exemplo. Escolha um aqui, ou peça a uma IA que sugira a partir do índice. Os de marca emprestam só o visual; o projeto continua com o seu nome.</p>"""

RODAPE = """</section><section class="gallery-link bib-levar" id="levar"><h2>Levar para um projeto</h2><p>Escolha um sistema acima e copie a instrução pronta para colar na IA que estiver usando. Sem sistema escolhido, copie o pedido de sugestão: a IA lê o índice e indica os que combinam com o projeto.</p><div class="bib-acoes"><button class="button" type="button" data-bib-copiar="escolha" disabled>Copiar instrução do sistema escolhido</button><button class="ds-use" type="button" data-bib-copiar="sugestao">Copiar pedido de sugestão</button></div><p class="bib-status" role="status" data-bib-status></p><pre class="bib-previa" data-bib-previa tabindex="0"></pre></section></main><footer><div class="wrap"><p class="bib-credito">Design systems do Masterpiece Web Studio, versão {versao}, usados com autorização do autor. <a href="licenses/design-systems.NOTICE.txt">Créditos e licenças das fontes</a>.</p></div></footer><div class="bib-barra" data-bib-barra hidden><p class="bib-barra__texto"><span class="bib-barra__rotulo">Escolhido</span> <strong data-bib-nome></strong> <span data-bib-modo></span></p><div class="bib-barra__acoes"><button class="bib-barra__copiar" type="button" data-bib-copiar="escolha">Copiar instrução para IA</button><button class="bib-barra__remover" type="button" data-bib-remover>Remover</button></div></div>"""


def gerar_galeria(catalogo):
    original = ler("lab", "design-systems.html")
    inicio_fatos = original.index('<div class="catalogue-facts">')
    fim_cards = original.rindex("</article>") + len("</article>")
    inicio_dialogo = original.index('<dialog class="ds-live"')
    miolo = original[inicio_fatos:fim_cards]
    miolo = trocar(miolo, 'src="../design-systems/', 'src="design-systems/', "imagens dos cards")
    if "../" in miolo:
        sys.exit("Sobrou um caminho '../' na galeria. Revise ferramentas/gerar.py.")
    dados = {"versao": catalogo["version"], "total": catalogo["count"]}
    escrever(CABECA.format(**dados) + miolo + RODAPE.format(**dados) + original[inicio_dialogo:], "index.html")

    script = ler("assets", "js", "design-systems.js")
    script = trocar(script, "const source = '../' + (", "const source = (", "caminho da prévia")
    script = trocar(script, "frame.src = `../design-systems/_specimen/", "frame.src = `design-systems/_specimen/", "caminho do Ver ao vivo")
    aviso = "/* Gerado por ferramentas/gerar.py a partir de assets/js/design-systems.js: só mudam os dois caminhos, que aqui partem da raiz. Não edite. */\n"
    escrever(aviso + script, "assets", "js", "galeria.js")


def main():
    catalogo, sistemas = carregar()
    gerar_index_json(catalogo, sistemas)
    gerar_indice_md(catalogo, sistemas)
    for s in sistemas:
        gerar_ficha(s)
    gerar_galeria(catalogo)
    print("Biblioteca versão %s: %d sistemas." % (catalogo["version"], len(sistemas)))
    print("Gerados: index.json, INDICE.md, %d fichas, index.html e assets/js/galeria.js." % len(sistemas))


if __name__ == "__main__":
    main()
