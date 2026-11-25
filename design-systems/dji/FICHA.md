# DJI (`dji`)

> Branco com ladrilhos quadrados de estúdio em cinza-névoa, toda ação numa pílula azul e Open Sans de tracking apertado. Uma etiqueta laranja marca a categoria.

**Estilo de marca.** Este sistema recria o visual da marca DJI como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (DJI) |
| Família | Tecnologia |
| Tags | branco, azul, pílula, produto, claro |
| Modos | padrão claro; não tem modo alternativo |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Calmo |
| Destaque nos títulos | Sem destaque |
| Fontes | Open Sans (display; pesos 400, 600) |

## Caráter

DJI. Showroom de produto bem iluminado. Branco, ladrilhos quadrados de estúdio em cinza-névoa, toda ação numa pílula azul de engenharia, Open Sans de tracking apertado em tinta quase preta e uma etiqueta laranja que marca a categoria.

- **Palavras-chave:** preciso, luminoso, de produto
- **Parece com:** loja de hardware de consumo, página de câmera e drone, vitrine de eletrônico premium
- **Nunca parece com:** luxo escuro, SaaS de cartões sombreados, varejo com selos coloridos

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FFFFFF` | a tela do showroom, a navegação e a barra de compra. |
| surface | `--ds-surface` | `#F5F5F5` | o fundo dos ladrilhos de produto e dos cartões. **surface-2 `#F7F9FA`**: painéis, faixa de links e rodapé da loja. |
| surface-2 | `--ds-surface-2` | `#F7F9FA` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#262626` | preto a 85 %, nunca preto puro. **text-muted `#595959`**: preto a 65 %, para texto de apoio e abas inativas (7:1). A navegação usa `#303233`. |
| text-muted | `--ds-text-muted` | `#595959` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#0070D5` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#006ACB` | o azul da ação um passo mais fundo nos links ("Saiba mais ›"), 5,35:1 no branco e 4,91:1 na névoa; o `#0070D5` puro ficaria em 4,5:1 na névoa, sem folga. |
| focus | `--ds-focus` | `#0070D5` | Anel de foco do teclado. |
| line | `--ds-line` | `#E8E8E8` | fios de FAQ e da barra de compra. **line-strong `#8C8C8C`**: o preto a 45 % das sobrancelhas, para bordas de campo (3,36:1). |
| line-strong | `--ds-line-strong` | `#8C8C8C` | Bordas de campos e controles. |
| success | `--ds-success` | `#2E8540` | Sucesso. |
| danger | `--ds-danger` | `#F5222D` | Erro. |
| warning | `--ds-warning` | `#c47f08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#0070D5` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#262626` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#BE4E04` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#8C8C8C` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#14876F` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Open Sans | `clamp(2.25rem, 1.6rem + 2vw, 3rem)` | 600 | 1.08 | -0.03em | none |
| Título de seção (`headline`) | Open Sans | `clamp(1.75rem, 1.4rem + 1.2vw, 2.5rem)` | 600 | 1.2 | -0.03em | none |
| Título (`title`) | Open Sans | `1.5rem` | 600 | 1.17 | -0.03em | none |
| Corpo (`body`) | Open Sans | `1rem` | 400 | 1.5 | -0.02em | none |
| Corpo pequeno (`body-sm`) | Open Sans | `0.875rem` | 400 | 1.43 | -0.02em | none |
| Rótulo (`label`) | Open Sans | `0.875rem` | 400 | 1.43 | -0.02em | none |

## Forma, espaço e movimento

- **Raios:** sm `8px`, md `0px`, lg `0px`, pílula `9999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 8px 16px rgb(0 0 0 / .1)`; sobreposição `0 16px 40px rgb(0 0 0 / .14)`
- **Seção:** `64px` (no celular `40px`); largura máxima `1200px`; margem lateral `clamp(16px, 3vw, 32px)`; vão entre cartões `16px`
- **Curvas:** saída `cubic-bezier(.22,1,.36,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `200ms`, toque `100ms`, revelação `700ms`, entrada `1000ms`, escalonamento `80ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-pill)` | `12px 20px` | `none` |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-pill)` | `11px 19px` | `1px solid var(--ds-text)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `32px` | `none` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-xs)` | `10px 12px` | `1px solid var(--ds-line-strong)` |
| Selo | `transparent` | `#B84B03` | `var(--ds-radius-md)` | `2px 0` | - |
| Navegação | `var(--ds-background)` | `#303233` | - | `10px 0` | `1px solid var(--ds-line)` |

## Faça

- fotografia de produto do usuário em ladrilhos quadrados de estúdio, com o texto centrado acima do render.
- toda ação em pílula azul; o par cheio e contorno para a ação secundária.
- Open Sans com tracking negativo; tinta em três degraus de opacidade.
- laranja só na etiqueta pequena de categoria.

## Não faça

- arredondar ladrilhos, cartões ou mídia; sombra em ladrilho; título acima de 600; tracking positivo; preto puro no texto.
- dois azuis na mesma superfície; laranja em botão ou fundo grande.

## Tom de voz

Tom de ficha de produto: frases curtas e objetivas, de 5 a 12 palavras, sem exclamação, voltadas ao uso. Nome do produto do usuário em destaque, seguido de uma linha de benefício. Especificações em algarismos com unidade e separador brasileiro ("249 g", "4K a 120 qps", "46 min de voo", "R$ 4.999"). CTAs de uma a três palavras com "›" nos links: "Comprar", "Saiba mais ›", "Comparar modelos".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="dji" data-mw-mode="light" data-mw-material="flat" data-mw-em="none">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=dji&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=dji&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/dji/DESIGN.md (licença MIT). Usado: paleta (azul de ação #0070D5, tintas #262626, #595959, #8C8C8C e #303233, névoa #F5F5F5, painéis #F7F9FA, fios, laranja de categoria #BE4E04, vermelho de erro), Open Sans e sua hierarquia (48/40/32/24 px a 600, corpo a 400, tracking de -0,02 a -0,03 em), raios (0 em ladrilhos e cartões, 8 px em cartões de opção, pílula em toda ação), ritmo de 64 px, vãos de 16 px, sombra de elemento flutuante

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.
