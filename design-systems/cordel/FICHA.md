# Cordel (`cordel`)

> Folheto de cordel e xilogravura. Tinta preta chapada sobre papel-jornal, com o talho da goiva.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Brasil |
| Tags | xilogravura, slab, nordeste, papel-jornal, preto |
| Modos | padrão claro; não tem modo alternativo |
| Material | Papel: cartões como folhas: textura discreta, sombra curta, borda fina |
| Movimento | Preciso |
| Destaque nos títulos | Marca-texto |
| Fontes | Alfa Slab One (display; pesos 400); Zilla Slab (body; pesos 400, 600; itálico) |

## Caráter

Cordel. Folheto de cordel e xilogravura do Nordeste. Tinta preta chapada sobre papel-jornal, slab pesada, moldura de gráfica e o branco que a goiva deixa na madeira. Para cultura popular, educação, editoras, festivais, turismo e marcas nordestinas.

- **Palavras-chave:** gráfico, popular, contundente
- **Parece com:** editora independente, festival de literatura, museu de cultura popular, curso de escrita, cachaça artesanal do sertão, programação de São João de cidade
- **Nunca parece com:** caricatura de cangaceiro, sol com rosto de clip-art, texto em sotaque escrito como piada, "rústico" de lata e juta

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#EFE5CC` | papel-jornal amarelado. **surface `#E6D9BA`**: o mesmo papel, mais manuseado. **surface-2 `#EFC9B4`**: papel de capa rosado, como a capa colorida dos folhetos; para selos, destaques e o cartão recomendado. |
| surface | `--ds-surface` | `#E6D9BA` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#EFC9B4` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#1A1612` | tinta de impressão, 14,4:1. **text-muted `#4D4335`**: 7,7:1. |
| text-muted | `--ds-text-muted` | `#4D4335` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#1A1612` | a tinta preta é a cor da ação, como na xilogravura. Botão em preto chapado com rótulo papel (14,4:1); links também pretos, sublinhados. |
| on-accent | `--ds-on-accent` | `#EFE5CC` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#1A1612` | Links e destaque em texto. |
| focus | `--ds-focus` | `#A8321E` | vermelho de segunda cor de gravura, 5,3:1; anel de 3 px que se distingue de tudo que é preto. |
| line | `--ds-line` | `#CDBE9C` | campos (5,1:1). Molduras usam a própria tinta. |
| line-strong | `--ds-line-strong` | `#6C5D46` | campos (5,1:1). Molduras usam a própria tinta. |
| success | `--ds-success` | `#3E6B2E` | Sucesso. |
| danger | `--ds-danger` | `#A8321E` | Erro. |
| warning | `--ds-warning` | `#a96e07` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#1A1612` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#A8321E` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#2B4A8C` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#3E6B2E` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#8A5E10` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Alfa Slab One | `clamp(2.5rem, 1.3rem + 3.6vw, 4.75rem)` | 400 | 0.98 | -0.01em | none |
| Título de seção (`headline`) | Alfa Slab One | `clamp(2rem, 1.3rem + 2.8vw, 3.6rem)` | 400 | 1.04 | normal | none |
| Título (`title`) | Zilla Slab | `clamp(1.35rem, 1.15rem + 0.8vw, 1.85rem)` | 600 | 1.15 | normal | none |
| Corpo (`body`) | Zilla Slab | `clamp(1.0625rem, 1rem + 0.28vw, 1.25rem)` | 400 | 1.55 | normal | none |
| Corpo pequeno (`body-sm`) | Zilla Slab | `1rem` | 400 | 1.5 | normal | none |
| Rótulo (`label`) | Zilla Slab | `0.8125rem` | 600 | 1.3 | 0.12em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `0px`, md `0px`, lg `0px`, pílula `999px`
- **Borda:** `3px`
- **Sombras:** elevada `0 2px 0 var(--ds-text), 0 16px 32px -16px rgb(var(--ds-text-rgb) / .35)`; sobreposição `0 28px 60px -20px rgb(var(--ds-text-rgb) / .4)`
- **Seção:** `120px` (no celular `68px`); largura máxima `1140px`; margem lateral `clamp(16px, 5vw, 48px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.2,.8,.2,1)`; entrada e saída `cubic-bezier(.7,0,.3,1)`
- **Durações:** hover `120ms`, toque `100ms`, revelação `500ms`, entrada `700ms`, escalonamento `90ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-sm)` | `16px 28px` | - |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-sm)` | `14px 26px` | `4px double var(--ds-text)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `32px` | `3px solid var(--ds-text)` |
| Campo | `#F6EFDC` | `var(--ds-text)` | `var(--ds-radius-sm)` | `14px 16px` | `2px solid var(--ds-text)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `4px 10px` | `1px solid var(--ds-text)` |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `16px 0` | `3px solid var(--ds-text)` |

## Faça

- encomende gravuras originais (ou desenhe no estilo, com preto chapado e talho) sobre o tema do produto, não sobre folclore genérico.
- credite gravador e poeta quando houver um; é cultura de autor.
- use os papéis de capa para separar seções e produtos.

## Não faça

- copiar ou "remixar" xilogravura existente; caricatura de cangaço, retirante ou seca.
- sotaque escrito como piada, rima forçada em texto de venda.
- cantos arredondados, sombra suave, gradiente, sans moderna.

## Tom de voz

Direta, oral e generosa, com cadência de quem conta história em voz alta. Pode abrir com um verso de verdade (escrito por poeta) numa seção de manifesto; o texto de venda é claro e sem rima forçada. Exemplos de CTA: "Quero o meu folheto", "Garantir minha vaga na oficina", "Conhecer os poetas".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="cordel" data-mw-mode="light" data-mw-material="paper" data-mw-em="highlight">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Alfa+Slab+One:wght@400&family=Zilla+Slab:ital,wght@0,400;0,600;1,400&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=cordel&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=cordel&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.
