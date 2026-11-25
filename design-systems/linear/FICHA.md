# Linear (`linear`)

> Preto azulado, cinza claro e um lavanda único na ação. Inter de tracking apertado sobre painéis de carvão com fio de 1 px.

**Estilo de marca.** Este sistema recria o visual da marca Linear como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (Linear) |
| Família | Produto escuro |
| Tags | escuro, produto, lavanda, sans, software |
| Modos | padrão escuro; não tem modo alternativo |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Preciso |
| Destaque nos títulos | Cor de destaque |
| Fontes | Inter (display; pesos 400, 500, 600); JetBrains Mono (mono; pesos 400) |

## Caráter

Linear. Produto em tela quase preta. Painéis de carvão com fio de 1 px, Inter com tracking bem negativo e um lavanda único reservado para a ação.

- **Palavras-chave:** preciso, denso, silencioso, técnico
- **Parece com:** página de produto de ferramenta de engenharia, changelog bem cuidado, painel de projeto
- **Nunca parece com:** landing colorida com três acentos, página clara de consultoria, vitrine com fotografia de banco

## Cores, modo escuro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#010102` | a tela. Quase preto com um toque de azul; o preto puro `#000000` nunca entra. |
| surface | `--ds-surface` | `#0F1011` | os dois primeiros degraus da escada. Cartões, painéis de produto e preços em surface; o plano recomendado, menus e estados de hover sobem para surface-2. Os degraus seguintes da referência (`#18191A`, `#191A1B`) ficam para submenus e dropdowns. |
| surface-2 | `--ds-surface-2` | `#141516` | os dois primeiros degraus da escada. Cartões, painéis de produto e preços em surface; o plano recomendado, menus e estados de hover sobem para surface-2. Os degraus seguintes da referência (`#18191A`, `#191A1B`) ficam para submenus e dropdowns. |
| text | `--ds-text` | `#F7F8F8` | títulos e corpo enfático, 19,6:1 na tela. |
| text-muted | `--ds-text-muted` | `#8A8F98` | descrições de cartão, lead do hero, colunas do rodapé. 6,4:1 na tela e 5,9:1 em surface. |
| accent | `--ds-accent` | `#5E6AD2` | o lavanda da marca, em preenchimento: botão principal, barra em destaque do gráfico, ponto da linha. Rótulo branco a 4,7:1. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#828FFF` | o lavanda quando vira texto ou link. É o tom de hover da própria referência, porque o lavanda base mede 4,43:1 na tela e não chega a 4,5:1. Dá 7,3:1. |
| focus | `--ds-focus` | `#5E69D1` | o lavanda de foco da referência, 4,4:1 na tela. |
| line | `--ds-line` | `#23252A` | fio de 1 px de todo cartão e divisor. |
| line-strong | `--ds-line-strong` | `#5A5A5E` | borda de campo. **Valor movido**: o fio forte da referência (`#34343A`) mede 1,7:1 na tela; clareei até o primeiro passo que dá 3:1 (3,04:1). |
| success | `--ds-success` | `#27A644` | o único verde semântico do marketing. **danger `#EB5757`**, só em erro. |
| danger | `--ds-danger` | `#EB5757` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#8A8F98` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#828FFF` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#27A644` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#F2C94C` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#EB5757` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Inter | `clamp(2.75rem, 1.4rem + 4.6vw, 5rem)` | 600 | 1.05 | -0.037em | none |
| Título de seção (`headline`) | Inter | `clamp(2rem, 1.3rem + 2.4vw, 3.5rem)` | 600 | 1.1 | -0.032em | none |
| Título (`title`) | Inter | `clamp(1.25rem, 1.1rem + 0.5vw, 1.375rem)` | 500 | 1.25 | -0.018em | none |
| Corpo (`body`) | Inter | `clamp(1rem, 0.97rem + 0.12vw, 1.0625rem)` | 400 | 1.5 | -0.003em | none |
| Corpo pequeno (`body-sm`) | Inter | `0.875rem` | 400 | 1.5 | normal | none |
| Rótulo (`label`) | Inter | `0.8125rem` | 500 | 1.3 | 0.03em | none |
| Mono (`mono`) | JetBrains Mono | `0.8125rem` | 400 | 1.5 | normal | none |

## Forma, espaço e movimento

- **Raios:** sm `4px`, md `8px`, lg `12px`, pílula `9999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 0 0 1px rgb(var(--ds-on-accent-rgb) / .06), 0 16px 40px -12px rgb(0 0 0 / .7)`; sobreposição `0 0 0 1px rgb(var(--ds-on-accent-rgb) / .08), 0 32px 80px -16px rgb(0 0 0 / .8)`
- **Seção:** `112px` (no celular `64px`); largura máxima `1240px`; margem lateral `clamp(16px, 4vw, 32px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.25,1,.5,1)`; entrada e saída `cubic-bezier(.65,0,.35,1)`
- **Durações:** hover `160ms`, toque `100ms`, revelação `640ms`, entrada `900ms`, escalonamento `40ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-md)` | `11px 16px` | - |
| Botão secundário | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `11px 16px` | `1px solid var(--ds-line)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-lg)` | `24px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `10px 12px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface-2)` | `#D0D6E0` | `var(--ds-radius-pill)` | `4px 11px` | `1px solid var(--ds-line)` |
| Navegação | `rgb(var(--ds-background-rgb) / .85)` | `var(--ds-text)` | - | `6px 0` | `1px solid var(--ds-line)` |

## Faça

- use o lavanda só no botão principal, no foco, nos links e na palavra em destaque.
- suba a hierarquia pela escada de superfícies, sem pular degrau.
- deixe a captura da interface do cliente ser a protagonista, em painel de 16 px.
- tracking negativo forte no título e positivo no rótulo.

## Não faça

- modo claro, segundo acento, gradiente atmosférico, cartão com holofote, lavanda como fundo de seção.
- botão em pílula ou título em 700.

## Tom de voz

Frases curtas e declarativas, de 6 a 14 palavras, registro de engenharia. Sem exclamação, sem adjetivo de entusiasmo. Números exatos e em algarismos ("2,4 s", "312 tarefas", "R$ 84.210"). CTAs de duas ou três palavras: "Começar agora", "Ver o changelog", "Falar com vendas".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="linear" data-mw-mode="dark" data-mw-material="flat" data-mw-em="accent">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=linear&mode=dark` (guia de estilo) e `design-systems/_specimen/index.html?ds=linear&mode=dark` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/linear.app/DESIGN.md (licença MIT). Usado: paleta (tela, escada de superfícies, fios, tintas, lavanda e verde), hierarquia tipográfica, raios, espaçamento, componentes e regras de uso

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.
