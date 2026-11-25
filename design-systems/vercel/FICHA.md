# Vercel (`vercel`)

> Tinta quase preta sobre branco, Geist com tracking negativo e rótulos em mono. Um gradiente de malha em azul, magenta e âmbar é a única cor.

**Estilo de marca.** Este sistema recria o visual da marca Vercel como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (Vercel) |
| Família | Minimalista |
| Tags | claro, monocromático, gradiente, sans, mono, software |
| Modos | padrão claro; não tem modo alternativo |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Preciso |
| Destaque nos títulos | Sem destaque |
| Fontes | Geist (display; pesos 400, 500, 600); Geist Mono (mono; pesos 400) |

## Caráter

Vercel. Duo de tinta quase preta sobre branco quase puro, Geist com tracking negativo, rótulos em Geist Mono e um gradiente de malha em azul, violeta, magenta e âmbar como única decoração.

- **Palavras-chave:** exato, monocromático, técnico, calmo
- **Parece com:** página de plataforma para desenvolvedores, documentação de produto, painel de deploy
- **Nunca parece com:** landing de varejo colorida, página de bem-estar, revista com serifa

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FAFAFA` | o corpo da página, branco a 98 %. **surface `#FFFFFF`**: cartões, diálogos e campos, branco puro sobre o fundo. **surface-2 `#F5F5F5`**: região embutida, fundo de editor de código claro, menu. |
| surface | `--ds-surface` | `#FFFFFF` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#F5F5F5` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#171717` | todo título e parágrafo, 17,2:1 no fundo. |
| text-muted | `--ds-text-muted` | `#4D4D4D` | subtítulos, descrições de cartão, links da navegação, 8,1:1. |
| accent | `--ds-accent` | `#171717` | a tinta é a ação. Botão em pílula preta com rótulo branco (17,9:1) e a faixa final invertida para o escuro, a troca de polaridade que a marca usa como profundidade entre seções. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#171717` | links e eyebrows ficam na tinta, sublinhados; a marca não colore texto de interface. |
| focus | `--ds-focus` | `#0070F3` | o azul de link da referência vira o anel de foco (4,4:1). |
| line | `--ds-line` | `#EBEBEB` | fio de 1 px de tabela, cartão e campo decorativo. |
| line-strong | `--ds-line-strong` | `#919191` | borda de campo. **Valor movido**: o cinza 500 da referência (`#A1A1A1`) mede 2,5:1 no fundo; escureci até o primeiro passo que dá 3:1 (3,02:1). |
| success | `--ds-success` | `#0070F3` | na referência o sucesso é o mesmo azul do link. **danger `#EE0000`**. |
| danger | `--ds-danger` | `#EE0000` | Erro. |
| warning | `--ds-warning` | `#c98208` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#0070F3` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#7928CA` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#FF0080` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#AB570A` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#00A29D` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Geist | `clamp(2.25rem, 1.6rem + 2vw, 3rem)` | 600 | 1 | -0.05em | none |
| Título de seção (`headline`) | Geist | `clamp(1.625rem, 1.35rem + 1vw, 2rem)` | 600 | 1.25 | -0.04em | none |
| Título (`title`) | Geist | `clamp(1.25rem, 1.15rem + 0.4vw, 1.5rem)` | 600 | 1.33 | -0.035em | none |
| Corpo (`body`) | Geist | `1rem` | 400 | 1.5 | normal | none |
| Corpo pequeno (`body-sm`) | Geist | `0.875rem` | 400 | 1.43 | -0.02em | none |
| Rótulo (`label`) | Geist Mono | `0.75rem` | 400 | 1.33 | 0.04em | uppercase |
| Mono (`mono`) | Geist Mono | `0.8125rem` | 400 | 1.54 | normal | none |

## Forma, espaço e movimento

- **Raios:** sm `6px`, md `8px`, lg `12px`, pílula `100px`
- **Borda:** `1px`
- **Sombras:** elevada `0 0 0 1px rgb(0 0 0 / .08), 0 2px 2px rgb(0 0 0 / .04), 0 8px 16px -4px rgb(0 0 0 / .04)`; sobreposição `0 0 0 1px rgb(0 0 0 / .08), 0 1px 1px rgb(0 0 0 / .02), 0 8px 16px -4px rgb(0 0 0 / .04), 0 24px 32px -8px rgb(0 0 0 / .06)`
- **Seção:** `120px` (no celular `64px`); largura máxima `1200px`; margem lateral `clamp(16px, 4vw, 24px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.2,.8,.2,1)`; entrada e saída `cubic-bezier(.65,0,.35,1)`
- **Durações:** hover `150ms`, toque `100ms`, revelação `600ms`, entrada `900ms`, escalonamento `50ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-pill)` | `12px 22px` | - |
| Botão secundário | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `12px 22px` | `1px solid var(--ds-line)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `24px` | `none` |
| Campo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `10px 12px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface)` | `var(--ds-text-muted)` | `var(--ds-radius-pill)` | `4px 10px` | `1px solid var(--ds-line)` |
| Navegação | `rgb(var(--ds-surface-rgb) / .88)` | `var(--ds-text)` | - | `10px 0` | `1px solid var(--ds-line)` |

## Faça

- reserve o preto para a ação e para a faixa invertida.
- títulos em Geist 600, caixa de frase, tracking negativo forte, ponto final quando couber.
- eyebrows e rótulos técnicos em Geist Mono caixa alta; o resto em Geist.
- o gradiente de malha inteiro, em escala de hero, atrás do produto.

## Não faça

- sexto acento, título em caixa alta, peso 700, sombra única pesada, gradiente em miniatura ou de uma cor só.
- parágrafo em mono.

## Tom de voz

Frases curtas, afirmativas, com ponto final; títulos de 3 a 7 palavras ("Seu caixa, visto em tempo real."). Registro técnico sem jargão vazio. Números em algarismos, com unidade colada ao valor ("120 ms", "99,99 %", "R$ 49"). CTAs de uma ou duas palavras: "Começar", "Ver a demo", "Falar com vendas".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="vercel" data-mw-mode="light" data-mw-material="flat" data-mw-em="none">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600&family=Geist+Mono:wght@400&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=vercel&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=vercel&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/vercel/DESIGN.md (licença MIT). Usado: paleta (tintas, escala de cinzas, azul de link, pares do gradiente), hierarquia tipográfica, raios, espaçamento, sombras empilhadas, componentes e regras de uso

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.
