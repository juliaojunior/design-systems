# Resend (`resend`)

> Preto absoluto, um título serifado enorme em peso 400 e um botão branco como o pixel mais claro da tela. Fios de branco translúcido e brilhos de cor quase apagados.

**Estilo de marca.** Este sistema recria o visual da marca Resend como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (Resend) |
| Família | Editorial |
| Tags | escuro, preto, serifa, editorial, mono, software |
| Modos | padrão escuro; não tem modo alternativo |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Calmo |
| Destaque nos títulos | Sem destaque |
| Fontes | Playfair Display (display; pesos 400); Inter (body; pesos 400, 500); Geist Mono (mono; pesos 400) |

## Caráter

Resend. Ferramenta de desenvolvedor com tipografia de revista. Preto absoluto, um título serifado enorme em peso 400, fios de branco translúcido, um botão branco como pixel mais claro da tela e brilhos atmosféricos de baixa opacidade.

- **Palavras-chave:** editorial, confiante, técnico, silencioso
- **Parece com:** revista impressa de tecnologia, documentação de API com bom gosto, página de lançamento literária
- **Nunca parece com:** SaaS colorido, landing com gradiente roxo, página clara de varejo

## Cores, modo escuro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#000000` | preto absoluto em toda página pública. Aqui o preto puro é a marca; um quase preto apagaria a impressão de página impressa. |
| surface | `--ds-surface` | `#0A0A0C` | cartões de recurso, preços e campos. **surface-2 `#101012`**: o degrau seguinte, para o plano em destaque, selos e o botão secundário. Blocos de código usam `#06060A`, um preto mais frio que o fundo. |
| surface-2 | `--ds-surface-2` | `#101012` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#FCFDFF` | branco com um fundo de azul, como papel, 20,6:1. **text-muted `#A1A4A5`**: texto de apoio e rótulos inativos, 8,4:1 no fundo e 7,9:1 em surface. |
| text-muted | `--ds-text-muted` | `#A1A4A5` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#FCFDFF` | o branco é o acento da marca. Botão branco com rótulo preto a 20,6:1, uma vez por tela. A faixa final da página vira a ilha clara, como o cartão de e-mail que a marca recorta no preto. |
| on-accent | `--ds-on-accent` | `#000000` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#FCFDFF` | links no mesmo branco, sublinhados. **focus `#3B9EFF`**: o azul de link da referência fica no foco. |
| focus | `--ds-focus` | `#3B9EFF` | Anel de foco do teclado. |
| line | `--ds-line` | `rgb(255 255 255 / .14)` | o fio estrutural de cartão, código e campo, em branco translúcido. Divisores de linha usam 6 % e os de rodapé, 4 %. |
| line-strong | `--ds-line-strong` | `#575A5D` | borda de campo. **Valor movido**: o cinza de desabilitado da referência (`#464A4D`) mede 2,3:1 no preto; clareei até o primeiro passo que dá 3:1. |
| success | `--ds-success` | `#11FF99` | Sucesso. |
| danger | `--ds-danger` | `#FF2047` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#3B9EFF` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#FF801F` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#11FF99` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#FF2047` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#FFC53D` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Playfair Display | `clamp(3rem, 1.4rem + 5.6vw, 6rem)` | 400 | 1 | -0.01em | none |
| Título de seção (`headline`) | Playfair Display | `clamp(2.25rem, 1.3rem + 3.4vw, 4.75rem)` | 400 | 1 | -0.01em | none |
| Título (`title`) | Inter | `clamp(1.25rem, 1.1rem + 0.5vw, 1.5rem)` | 500 | 1.4 | -0.017em | none |
| Corpo (`body`) | Inter | `clamp(1rem, 0.96rem + 0.2vw, 1.125rem)` | 400 | 1.5 | normal | none |
| Corpo pequeno (`body-sm`) | Inter | `0.875rem` | 400 | 1.43 | normal | none |
| Rótulo (`label`) | Inter | `0.875rem` | 500 | 1.43 | 0.025em | none |
| Mono (`mono`) | Geist Mono | `0.8125rem` | 400 | 1.6 | normal | none |

## Forma, espaço e movimento

- **Raios:** sm `6px`, md `8px`, lg `12px`, pílula `9999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 0 0 1px rgb(var(--ds-line-rgb) / .14), 0 16px 40px -16px rgb(var(--ds-background-rgb) / .9)`; sobreposição `0 0 0 1px rgb(var(--ds-line-rgb) / .14), 0 32px 80px -24px rgb(var(--ds-background-rgb) / .95)`
- **Seção:** `112px` (no celular `64px`); largura máxima `1200px`; margem lateral `clamp(16px, 4vw, 32px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `200ms`, toque `100ms`, revelação `800ms`, entrada `1100ms`, escalonamento `70ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-md)` | `10px 16px` | - |
| Botão secundário | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-md)` | `10px 16px` | `1px solid rgb(var(--ds-line-rgb) / .14)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-lg)` | `32px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `10px 14px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-text-muted)` | `var(--ds-radius-pill)` | `4px 10px` | `1px solid var(--ds-line)` |
| Navegação | `rgb(var(--ds-background-rgb) / .8)` | `var(--ds-text)` | - | `8px 0` | `1px solid rgb(var(--ds-line-rgb) / .06)` |

## Faça

- preto absoluto em toda página, branco como único preenchimento claro.
- títulos de seção na serifa em peso 400, entrelinha 1,0.
- profundidade por fio translúcido e luminância.
- um brilho de cor por seção, no topo, em baixa opacidade.

## Não faça

- quase preto no fundo, acento sólido em botão ou superfície, sombra em cartão, corpo em 600, entrelinha solta na serifa, fotografia como protagonista.

## Tom de voz

Confiante e enxuta, com um pé na literatura: títulos de 2 a 4 palavras, frases de apoio de 12 a 20 palavras, sem exclamação. Números em algarismos e exatos ("99,9 % de entrega", "3 linhas de código"). CTAs de duas palavras: "Começar agora", "Ler a documentação".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="resend" data-mw-mode="dark" data-mw-material="flat" data-mw-em="none">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400&family=Inter:wght@400;500&family=Geist+Mono:wght@400&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=resend&mode=dark` (guia de estilo) e `design-systems/_specimen/index.html?ds=resend&mode=dark` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/resend/DESIGN.md (licença MIT). Usado: paleta (preto, superfícies, tintas, fios translúcidos, acentos e seus brilhos), hierarquia tipográfica e as substitutas indicadas, raios, espaçamento, níveis de elevação, componentes e regras de uso

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.
