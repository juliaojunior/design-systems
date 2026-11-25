#!/usr/bin/env python3
"""Baixa, para dentro deste repositório, os arquivos da biblioteca de design
systems do Masterpiece Web Studio (usados com autorização do autor).

Uso, na raiz do repositório:
  python3 ferramentas/baixar.py          só o que ainda não existe na pasta
  python3 ferramentas/baixar.py --tudo   baixa de novo todos os arquivos (atualização)

Depois de baixar, rode:  python3 ferramentas/gerar.py

Só usa a biblioteca padrão do Python. Pode ser interrompido e rodado de novo.
"""
import json
import os
import re
import sys
import time
from urllib.error import HTTPError, URLError
from urllib.parse import urljoin
from urllib.request import Request, urlopen

BASE = os.environ.get("DS_BASE", "https://packs.squads.sh/masterpiece-web-studio/")
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # a raiz do repositório
TUDO = "--tudo" in sys.argv
CATALOGO = "assets/js/design-systems-catalogue.js"

# Arquivos compartilhados por todos os sistemas (galeria, CSS base, páginas-modelo).
COMPARTILHADOS = [
    "lab/design-systems.html", "lab/catalogue.css",
    "assets/css/page.css", "assets/css/revision.css",
    "assets/css/design-systems.css", "assets/css/my-website.css",
    CATALOGO, "assets/js/my-website-catalogue.js",
    "assets/js/my-website.js", "assets/js/design-systems.js",
    "assets/js/mw/surface.css", "assets/js/mw/relief.css", "assets/js/mw/cell-grid.css",
    "assets/js/mw/bar-chart.css", "assets/js/mw/ds-bridge.css",
    "design-systems/ds-base.css", "design-systems/ds-components.css",
    "design-systems/_specimen/styleguide.html", "design-systems/_specimen/index.html",
    "design-systems/_specimen/bar-chart.bundle.js",
    "licenses/design-systems.NOTICE.txt", "assets/media/favicon.png",
]
# Arquivos de cada sistema. O motif.css é opcional: alguns sistemas não têm.
POR_SISTEMA = ["tokens.css", "tokens.json", "guide.js", "motif.css"]
OPCIONAIS = {"motif.css"}

CAMINHO_SEGURO = re.compile(r"^[A-Za-z0-9_][A-Za-z0-9_./-]*$")
baixados, pulados, ausentes, falhas = [], [], [], []


def seguro(caminho):
    """Aceita só caminhos simples, dentro da pasta de saída."""
    return bool(caminho) and CAMINHO_SEGURO.match(caminho) and ".." not in caminho.split("/")


def baixar(caminho):
    """Baixa BASE/caminho para OUT/caminho. Devolve True se o arquivo existe no disco."""
    if not seguro(caminho):
        falhas.append((caminho, "caminho recusado"))
        return False
    destino = os.path.join(OUT, *caminho.split("/"))
    if not TUDO and os.path.isfile(destino) and os.path.getsize(destino) > 0:
        pulados.append(caminho)
        return True
    pedido = Request(BASE + caminho, headers={"User-Agent": "Mozilla/5.0 (download autorizado pelo autor)"})
    for tentativa in range(3):
        try:
            with urlopen(pedido, timeout=30) as resposta:
                dados = resposta.read()
            os.makedirs(os.path.dirname(destino), exist_ok=True)
            with open(destino, "wb") as arquivo:
                arquivo.write(dados)
            baixados.append(caminho)
            time.sleep(0.05)  # pausa curta para não sobrecarregar o site
            return True
        except HTTPError as erro:
            if erro.code == 404:
                (ausentes if os.path.basename(caminho) in OPCIONAIS else falhas).append((caminho, "404"))
                return False
            motivo = "HTTP %d" % erro.code
        except (URLError, OSError) as erro:
            motivo = str(erro)
        time.sleep(1 + tentativa)
    falhas.append((caminho, motivo))
    return False


def referencias(caminho):
    """Arquivos locais citados por um CSS (url, @import) ou HTML (script, folha de estilo)."""
    with open(os.path.join(OUT, *caminho.split("/")), encoding="utf-8", errors="replace") as arquivo:
        texto = arquivo.read()
    if caminho.endswith(".css"):
        achados = re.findall(r"url\(\s*['\"]?([^'\")]+)", texto) + re.findall(r"@import\s+['\"]([^'\"]+)", texto)
    else:
        achados = re.findall(r"<script[^>]+src=\"([^\"]+)\"", texto) + re.findall(r"<link[^>]+href=\"([^\"]+\.css)\"", texto)
    saida = set()
    for ref in achados:
        ref = ref.strip().split("#")[0].split("?")[0]
        if not ref or ref.startswith(("data:", "%23", "http:", "https:", "//")):
            continue
        absoluto = urljoin(BASE + caminho, ref)
        if absoluto.startswith(BASE) and seguro(absoluto[len(BASE):]):
            saida.add(absoluto[len(BASE):])
    return saida


def main():
    print("Origem: " + BASE)
    print("Destino: " + OUT)
    if not baixar(CATALOGO):
        sys.exit("Não consegui baixar o catálogo. Verifique a internet e tente de novo.")
    with open(os.path.join(OUT, *CATALOGO.split("/")), encoding="utf-8") as arquivo:
        texto = arquivo.read()
    inicio = texto.index("{", texto.index("MasterpieceDesignSystems"))
    catalogo = json.loads(texto[inicio:texto.rindex("}") + 1])
    sistemas = catalogo["systems"]
    print("Catálogo versão %s, %d sistemas." % (catalogo.get("version", "?"), len(sistemas)))

    fila = list(COMPARTILHADOS)
    for sistema in sistemas:
        sid = sistema["id"]
        if not re.match(r"^[a-z0-9-]+$", sid):
            falhas.append((sid, "id recusado"))
            continue
        fila += ["design-systems/%s/%s" % (sid, nome) for nome in POR_SISTEMA]
        fila += [sistema[chave] for chave in ("preview", "previewAlt", "guide", "guideAlt") if sistema.get(chave)]

    vistos = set()
    while fila:
        caminho = fila.pop(0)
        if caminho in vistos:
            continue
        vistos.add(caminho)
        if baixar(caminho) and caminho.endswith((".css", ".html")):
            fila += [ref for ref in referencias(caminho) if ref not in vistos]
        if len(vistos) % 50 == 0:
            print("  %d arquivos verificados..." % len(vistos))

    print("\nBaixados agora: %d | já existiam: %d | opcionais ausentes: %d | falhas: %d"
          % (len(baixados), len(pulados), len(ausentes), len(falhas)))
    for caminho, motivo in falhas:
        print("  FALHA  %s  (%s)" % (caminho, motivo))
    if falhas:
        print("Houve falhas. Rode o script de novo: ele só baixa o que faltou.")
    else:
        print("Pronto. Agora rode: python3 ferramentas/gerar.py")


if __name__ == "__main__":
    main()
