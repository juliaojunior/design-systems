# Framer (`framer`)

> Prancheta preta com títulos brancos de tracking apertado, pílula branca para a ação e cartões de gradiente violeta, magenta e laranja.

**Estilo de marca.** Este sistema recria o visual da marca Framer como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (Framer) |
| Família | Produto escuro |
| Tags | escuro, gradiente, pílula, sites, criação |
| Modos | padrão escuro; não tem modo alternativo |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Cinematográfico |
| Destaque nos títulos | Sem destaque |
| Fontes | Figtree (display; pesos 500); Inter (body; pesos 400, 500) |

## Caráter

Framer. Prancheta preta, títulos brancos enormes com tracking apertado ao extremo, pílula branca para a ação, azul só nos links e cartões de gradiente vivo em violeta, magenta e laranja.

- **Palavras-chave:** confiante, cinematográfico, preciso
- **Parece com:** lançamento de ferramenta de criação, portfólio de estúdio, vitrine de sites
- **Nunca parece com:** página clara de serviço local, revista impressa, banco

## Cores, modo escuro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#090909` | preto com um toque de calor, em todas as faixas. |
| surface | `--ds-surface` | `#141414` | os dois degraus de elevação. Hierarquia no escuro sai da superfície, não da opacidade do texto. |
| surface-2 | `--ds-surface-2` | `#1C1C1C` | os dois degraus de elevação. Hierarquia no escuro sai da superfície, não da opacidade do texto. |
| text | `--ds-text` | `#FFFFFF` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#999999` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#FFFFFF` | a pílula branca da ação, 21:1. |
| on-accent | `--ds-on-accent` | `#000000` | a pílula branca da ação, 21:1. |
| accent-text | `--ds-accent-text` | `#0099FF` | o azul de sinal, 6,6:1 no fundo. Nunca vira fundo de botão. |
| focus | `--ds-focus` | `#0099FF` | o azul de sinal, 6,6:1 no fundo. Nunca vira fundo de botão. |
| line | `--ds-line` | `#262626` | divisores. **line-strong `#5F5F5F`**: a referência não tem borda de controle; usei o primeiro cinza que passa de 3:1 no fundo. |
| line-strong | `--ds-line-strong` | `#5F5F5F` | Bordas de campos e controles. |
| success | `--ds-success` | `#22C55E` | Sucesso. |
| danger | `--ds-danger` | `#FF5577` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#0099FF` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#D44DF0` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#FF7A3D` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#6A4CF5` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#FF5577` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Figtree | `clamp(3rem, 0.9rem + 7.2vw, 6.875rem)` | 500 | 0.9 | -0.05em | none |
| Título de seção (`headline`) | Figtree | `clamp(2.25rem, 1.1rem + 3.6vw, 3.875rem)` | 500 | 1 | -0.05em | none |
| Título (`title`) | Figtree | `clamp(1.375rem, 1.1rem + 1vw, 2rem)` | 500 | 1.13 | -0.03em | none |
| Corpo (`body`) | Inter | `clamp(0.9375rem, 0.9rem + 0.2vw, 1.0625rem)` | 400 | 1.4 | -0.01em | none |
| Corpo pequeno (`body-sm`) | Inter | `0.875rem` | 500 | 1.4 | -0.01em | none |
| Rótulo (`label`) | Inter | `0.875rem` | 500 | 1.2 | -0.01em | none |

## Forma, espaço e movimento

- **Raios:** sm `6px`, md `10px`, lg `20px`, pílula `9999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 0.5px 0 rgb(var(--ds-text-rgb) / .1), 0 10px 30px rgb(var(--ds-on-accent-rgb) / .35)`; sobreposição `0 30px 80px -15px rgb(var(--ds-on-accent-rgb) / .7)`
- **Seção:** `96px` (no celular `64px`); largura máxima `1200px`; margem lateral `clamp(20px, 4vw, 30px)`; vão entre cartões `20px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `200ms`, toque `100ms`, revelação `900ms`, entrada `1200ms`, escalonamento `80ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-pill)` | `10px 18px` | - |
| Botão secundário | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `10px 18px` | `none` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-lg)` | `24px` | `none` |
| Campo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `10px 14px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `6px 12px` | - |
| Navegação | `rgb(var(--ds-background-rgb) / .88)` | `var(--ds-text)` | - | `10px 0` | `none` |

## Faça

- uma frase por faixa, display enorme e apertado, muito preto em volta.
- um ou dois cartões de gradiente por página, como vitrine.
- hierarquia por superfície (fundo, `surface`, `surface-2`).
- a página leva o nome e a marca do usuário. Nunca o nome, o logotipo, o emblema, a mascote, os slogans, as fotos de produto ou os ícones da marca de referência.

## Não faça

- versão clara, gradiente em fundo de seção inteira, azul em botão.
- botão quadrado ou de contorno; afrouxar o tracking do display "para acessibilidade".
- um segundo acento além do azul e da família de gradientes.
- tela de login, de pagamento ou de credenciais que imite a marca de referência.

## Tom de voz

Frases de efeito curtas, de 3 a 8 palavras no título ("Seu site, do jeito que você imaginou"), e apoio de uma frase só. Tom confiante e técnico, sem adjetivo empilhado. Números em algarismos e unidades curtas ("10x mais rápido", "R$ 49/mês"). Sem exclamação.

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="framer" data-mw-mode="dark" data-mw-material="flat" data-mw-em="none">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Figtree:wght@500&family=Inter:wght@400;500&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=framer&mode=dark` (guia de estilo) e `design-systems/_specimen/index.html?ds=framer&mode=dark` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/framer/DESIGN.md (licença MIT). Usado: paleta escura, azul de sinal, família de gradientes, hierarquia tipográfica (tracking de -5 % no display), raios, sombras de borda clara e componentes

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.
