# Mercury (`mercury`)

> Noite violeta-tinta, uma pílula índigo para a ação e as outras translúcidas, tipografia leve e um orbe luminoso atrás do produto.

**Estilo de marca.** Este sistema recria o visual da marca Mercury como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (Mercury) |
| Família | Produto escuro |
| Tags | noturno, índigo, leve, banco-digital, translúcido |
| Modos | padrão escuro; alternativo claro |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Calmo |
| Destaque nos títulos | Cor de destaque |
| Fontes | Albert Sans (display; pesos 400, 500) |

## Caráter

Mercury. O estilo visual da Mercury. Uma noite violeta-tinta no hero, cartões um tom acima, uma única pílula índigo para a ação e o resto em pílulas translúcidas, com tipografia leve e um orbe luminoso atrás do produto. Tem o dia claro das páginas de produto como modo alternativo.

- **Palavras-chave:** calmo, preciso, noturno
- **Parece com:** banco digital para empresas, painel financeiro premium, software de tesouraria
- **Nunca parece com:** app colorido de varejo, página de cripto agitada, banco tradicional

## Cores, modo escuro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#171721` | a noite, com fundo violeta. **surface `#1E1E2A`**: cartões, um degrau acima. **surface-2 `#353644`**: a pílula translúcida da referência (lavanda-acinzentado a 20 % sobre a noite), em valor sólido, para selos e chips. |
| surface | `--ds-surface` | `#1E1E2A` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#353644` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#EDEDF3` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#C3C3CC` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#5266EB` | o índigo, só na ação mais importante da tela, com rótulo branco a 4,7:1. Como texto na noite ele usa a pervinca **`#9CB4E8`** (8,6:1), a outra cor da marca. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#9CB4E8` | Links e destaque em texto. |
| focus | `--ds-focus` | `#9CB4E8` | Anel de foco do teclado. |
| line | `--ds-line` | `rgb(195 195 204 / .16)` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#70707D` | Bordas de campos e controles. |
| success | `--ds-success` | `#5FBF8F` | deste sistema, também dessaturados. |
| danger | `--ds-danger` | `#F07A7A` | deste sistema, também dessaturados. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#5266EB` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#9CB4E8` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#5FBF8F` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#E3A857` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#C3C3CC` | Gráficos: série 5. |

## Cores, modo claro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FBFCFD` | Fundo da página. |
| surface | `--ds-surface` | `#EDECFB` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#FFFFFF` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#28253B` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#554E7B` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#5266EB` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#4B5DE1` | Links e destaque em texto. |
| focus | `--ds-focus` | `#4B5DE1` | Anel de foco do teclado. |
| line | `--ds-line` | `#C3C3CC` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#70707D` | Bordas de campos e controles. |
| success | `--ds-success` | `#35986B` | Sucesso. |
| danger | `--ds-danger` | `#E26E6E` | Erro. |
| warning | `--ds-warning` | `#bc7a08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#5266EB` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#7187B8` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#35986B` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#B47C25` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#70707D` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Albert Sans | `clamp(2.5rem, 1.6rem + 2.4vw, 3.25rem)` | 500 | 1.1 | 0 | none |
| Título de seção (`headline`) | Albert Sans | `clamp(2rem, 1.4rem + 1.7vw, 2.625rem)` | 500 | 1.15 | 0.01em | none |
| Título (`title`) | Albert Sans | `clamp(1.375rem, 1.15rem + 0.7vw, 1.75rem)` | 500 | 1.2 | 0.015em | none |
| Corpo (`body`) | Albert Sans | `1rem` | 400 | 1.45 | normal | none |
| Corpo pequeno (`body-sm`) | Albert Sans | `0.875rem` | 400 | 1.4 | 0.005em | none |
| Rótulo (`label`) | Albert Sans | `0.8125rem` | 500 | 1.2 | 0.02em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `8px`, md `12px`, lg `16px`, pílula `40px`
- **Borda:** `1px`
- **Sombras:** elevada `0 1px 2px rgb(40 37 59 / .06), 0 12px 32px -12px rgb(40 37 59 / .18)`; sobreposição `0 30px 80px -20px rgb(0 0 0 / .55)`
- **Seção:** `128px` (no celular `72px`); largura máxima `1140px`; margem lateral `clamp(16px, 4vw, 40px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.65,0,.35,1)`
- **Durações:** hover `240ms`, toque `100ms`, revelação `900ms`, entrada `1200ms`, escalonamento `70ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-pill)` | `10px 20px` | - |
| Botão secundário | `rgb(var(--ds-text-rgb) / .12)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `10px 20px` | `1px solid rgb(var(--ds-text-rgb) / .3)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `32px` | `none` |
| Campo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `12px 20px` | `1px solid var(--ds-line-strong)` |
| Selo | `rgb(var(--ds-accent-rgb) / .2)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `4px 12px` | - |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `14px 0` | `none` |

## Faça

- um único botão índigo cheio por tela; o resto translúcido.
- tipografia leve, sem negrito; títulos com tracking levemente positivo.
- cartões separados do fundo por cor, nunca por fio forte ou sombra pesada.
- luz no lugar de gradiente: o orbe, uma tela de produto acesa.

## Não faça

- botão vazado de fio duro ou de canto reto.
- tinta clara do dia sobre a noite, ou o contrário.
- verde e laranja de status no cromo da página; eles vivem só dentro de telas e gráficos.

## Tom de voz

Frases sóbrias, de tom quase institucional, com uma ideia por frase. Registro adulto, em segunda pessoa, sem exclamação. Números grandes com sufixo e sem enfeite ("18 mil empresas", "R$ 5 bi movimentados"), percentuais com espaço ("15 %"). CTAs curtos e diretos: "Abrir conta", "Ver demonstração", "Falar com vendas".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="mercury" data-mw-mode="dark" data-mw-material="flat" data-mw-em="accent">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Albert+Sans:wght@400;500&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=mercury&mode=dark` (guia de estilo) e `design-systems/_specimen/index.html?ds=mercury&mode=dark` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/mercury/DESIGN.md (licença MIT). Usado: paleta dos dois mundos (noite, noite elevada, índigo, pervinca, lavanda, tinta, névoa, ardósia), hierarquia tipográfica de pesos leves e tracking positivo, raios, espaçamento, botões translúcidos e descrição dos componentes e das ilustrações luminosas

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.
