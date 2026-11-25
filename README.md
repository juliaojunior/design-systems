# Biblioteca de design systems

128 design systems prontos para usar nos meus projetos: 60 estilos autorais e 68 estilos de marca, em 17 famílias. Dá para escolher um na galeria ou pedir a uma IA que sugira a partir do índice.

Os design systems são do **Masterpiece Web Studio**, versão 1.6.0, usados com autorização do autor. Origem: <https://packs.squads.sh/masterpiece-web-studio/lab/design-systems.html>. Os créditos e as licenças das fontes de cada sistema estão em `licenses/design-systems.NOTICE.txt`.

## Como usar

**Para escolher olhando:** abra `index.html` (do disco ou pelo site). Filtre por família, veja o guia de estilo e a página de exemplo em "Ver ao vivo" e clique em "Usar este design system". A barra que aparece copia a instrução pronta para colar na IA.

**Para a IA sugerir:** na galeria, use "Copiar pedido de sugestão", descreva o projeto no lugar indicado e cole na IA. Ela lê o `INDICE.md`, indica três sistemas e espera a escolha.

**Para uma IA que já tem acesso a esta pasta** (Claude Code, por exemplo): basta dizer "leia o `LEIA-ME-IA.md` da biblioteca de design systems e sugira um sistema para este projeto".

Em cada projeto, a escolha fica registrada em `docs/design-system.md`, a partir de `modelos/design-system.md`.

## O que tem aqui

| Caminho | O que é | Origem |
|---|---|---|
| `index.html` | A galeria | Gerado |
| `LEIA-ME-IA.md` | Instruções para qualquer modelo de IA | Escrito à mão |
| `INDICE.md`, `index.json` | Índice dos 128 sistemas | Gerado |
| `design-systems/<id>/FICHA.md` | Ficha de cada sistema em texto | Gerado |
| `design-systems/<id>/tokens.css`, `tokens.json`, `guide.js`, `motif.css`, `*.webp` | Os arquivos de cada sistema | Baixado |
| `design-systems/ds-base.css`, `ds-components.css`, `_specimen/` | Kit de componentes e páginas-modelo | Baixado |
| `assets/`, `lab/` | Estilos e scripts da galeria original | Baixado |
| `assets/css/galeria.css`, `assets/js/escolha-ia.js` | A parte própria da galeria | Escrito à mão |
| `assets/js/galeria.js` | Script da galeria com os caminhos da raiz | Gerado |
| `modelos/design-system.md` | Modelo do registro da escolha em um projeto | Escrito à mão |
| `ferramentas/baixar.py`, `ferramentas/gerar.py` | Scripts de atualização | Escrito à mão |
| `licenses/design-systems.NOTICE.txt` | Créditos e licenças | Baixado |

Regra prática: arquivo baixado ou gerado não se edita à mão. O baixado é sobrescrito por uma atualização; o gerado, pelo `gerar.py`.

## Como atualizar

Quando o autor publicar uma versão nova:

```bash
python3 ferramentas/baixar.py --tudo   # baixa de novo todos os arquivos da origem
python3 ferramentas/gerar.py           # refaz índice, fichas e galeria
```

Sem `--tudo`, o `baixar.py` só busca o que ainda não existe na pasta. Os dois scripts usam apenas o Python que já vem no Ubuntu.

## Publicação

O site é estático: não tem etapa de build. Na Vercel, importe o repositório com o preset "Other" e deixe os campos de build vazios. O `vercel.json` pede aos buscadores que não indexem o site.

Depois de publicar, confira dois pontos na galeria: as imagens dos cards e o "Ver ao vivo" de um sistema qualquer.

O material é de outra pessoa e foi liberado para uso. Recomendação: manter o repositório privado e não divulgar o endereço do site, a menos que o autor concorde com a publicação aberta.
