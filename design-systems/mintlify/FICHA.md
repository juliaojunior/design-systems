# Mintlify (`mintlify`)

> Branco limpo sob um céu azul que desce até o creme, verde-menta só nas ações. Inter 600 apertada nos títulos e código em Geist Mono.

**Estilo de marca.** Este sistema recria o visual da marca Mintlify como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (Mintlify) |
| Família | Tecnologia |
| Tags | sans, claro, documentação, menta, gradiente |
| Modos | padrão claro; não tem modo alternativo |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Preciso |
| Destaque nos títulos | Marca-texto |
| Fontes | Inter (body; pesos 400, 500, 600); Geist Mono (mono; pesos 400) |

## Caráter

Mintlify. Documentação com cara de produto. Branco limpo, céu azul que desce até o creme no topo da página, um verde-menta só nas ações e no destaque, Inter 600 com tracking negativo e código em Geist Mono.

- **Palavras-chave:** técnico, arejado, preciso
- **Parece com:** portal de documentação de API, ferramenta para desenvolvedores, base de conhecimento
- **Nunca parece com:** 

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FFFFFF` | a tela é branca; o cinza `#F7F7F7` pinta faixas de apoio e cartões de recurso. **surface-2 `#FAFAFA`** fica para o FAQ e listas alternadas. |
| surface | `--ds-surface` | `#F7F7F7` | a tela é branca; o cinza `#F7F7F7` pinta faixas de apoio e cartões de recurso. **surface-2 `#FAFAFA`** fica para o FAQ e listas alternadas. |
| surface-2 | `--ds-surface-2` | `#FAFAFA` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#0A0A0A` | títulos e corpo, 19,8:1 no branco. |
| text-muted | `--ds-text-muted` | `#3A3A3C` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#00D4A4` | o verde-menta, sempre como preenchimento (botão em pílula, faixa final, contorno do plano em destaque), com rótulo `#0A0A0A` a 10,3:1. Como texto ele mede só 1,92:1 no branco, por isso **accent-text** e **focus** usam o gêmeo escuro `#00825B` (o `#00B48A` da referência escurecido até 4,83:1). |
| on-accent | `--ds-on-accent` | `#0A0A0A` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#00825B` | Links e destaque em texto. |
| focus | `--ds-focus` | `#00825B` | Anel de foco do teclado. |
| line | `--ds-line` | `#E5E5E5` | o fio de 1 px de cartões, navegação e tabelas. **line-strong `#888888`**: borda de campo, 3,5:1. |
| line-strong | `--ds-line-strong` | `#888888` | Bordas de campos e controles. |
| success | `--ds-success` | `#1BA673` | os tons de anotação e de erro da documentação. |
| danger | `--ds-danger` | `#D45656` | os tons de anotação e de erro da documentação. |
| warning | `--ds-warning` | `#c47f08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#00A377` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#3772CF` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#F55A3C` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#C37D0D` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#3A3A3C` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Inter | `clamp(2.5rem, 1.35rem + 4.4vw, 4.5rem)` | 600 | 1.05 | -0.028em | none |
| Título de seção (`headline`) | Inter | `clamp(2rem, 1.45rem + 2.2vw, 3rem)` | 600 | 1.1 | -0.021em | none |
| Título (`title`) | Inter | `clamp(1.125rem, 1rem + 0.5vw, 1.375rem)` | 600 | 1.3 | normal | none |
| Corpo (`body`) | Inter | `1rem` | 400 | 1.5 | normal | none |
| Corpo pequeno (`body-sm`) | Inter | `0.875rem` | 400 | 1.5 | normal | none |
| Rótulo (`label`) | Inter | `0.75rem` | 600 | 1.4 | 0.045em | uppercase |
| Mono (`mono`) | Geist Mono | `0.8125rem` | 400 | 1.5 | normal | none |

## Forma, espaço e movimento

- **Raios:** sm `6px`, md `8px`, lg `12px`, pílula `9999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 4px 12px rgb(0 0 0 / .08)`; sobreposição `0 24px 48px -8px rgb(0 0 0 / .12)`
- **Seção:** `96px` (no celular `64px`); largura máxima `1280px`; margem lateral `clamp(16px, 4vw, 32px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `180ms`, toque `100ms`, revelação `700ms`, entrada `1000ms`, escalonamento `50ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-pill)` | `10px 20px` | - |
| Botão secundário | `rgb(var(--ds-background-rgb) / .72)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `10px 20px` | `1px solid var(--ds-line)` |
| Cartão | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-lg)` | `24px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-md)` | `12px 16px` | `1px solid var(--ds-line-strong)` |
| Selo | `rgb(var(--ds-accent-rgb) / .16)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `3px 10px` | - |
| Navegação | `rgb(var(--ds-background-rgb) / .92)` | `var(--ds-text)` | - | `14px 0` | `1px solid var(--ds-line)` |

## Faça

- guarde a menta para o botão principal, o realce e o plano em destaque; um elemento menta por dobra basta.
- mantenha o céu só no hero; abaixo dele, superfícies planas, fios e tipografia densa.
- código sempre em Geist Mono e prosa sempre em Inter.

## Não faça

- menta em texto corrido ou em grandes áreas; como texto, use `#00825B`.
- um segundo gradiente, sombras grandes em cartões comuns ou cantos maiores que 12 px.

## Tom de voz

Frases curtas e diretas, em segunda pessoa, com verbos de ação ("publique", "conecte", "comece"). Registro técnico sem jargão de venda; uma ideia por frase. Números em algarismos com a unidade junto ("3 minutos", "99,9 % de disponibilidade", "R$ 0 no plano grátis"). CTAs de duas a quatro palavras: "Começar grátis", "Falar com a equipe", "Ver a documentação".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="mintlify" data-mw-mode="light" data-mw-material="flat" data-mw-em="highlight">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Geist+Mono:wght@400&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=mintlify&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=mintlify&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/mintlify/DESIGN.md (licença MIT). Usado: papéis de cor, hierarquia tipográfica, raios, espaçamento, sombras e componentes; o gradiente de céu do hero

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.
