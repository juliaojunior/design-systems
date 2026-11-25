# Nike (`nike`)

> Preto e branco absolutos, manchete condensada gigante em caixa alta sobre uma placa preta, pílulas pretas e cartões retos no cinza de estúdio.

**Estilo de marca.** Este sistema recria o visual da marca Nike como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (Nike) |
| Família | Editorial |
| Tags | condensada, claro, esporte, monocromático, caixa-alta |
| Modos | padrão claro; não tem modo alternativo |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Preciso |
| Destaque nos títulos | Sem destaque |
| Fontes | Anton (display; pesos 400); Instrument Sans (body; pesos 400, 500) |

## Caráter

Nike. Catálogo atlético em preto e branco, manchete condensada gigante em caixa alta, pílulas pretas, cartões retos sobre cinza de estúdio e nenhuma sombra.

- **Palavras-chave:** atlético, absoluto, cinético
- **Parece com:** catálogo de lançamento esportivo, campanha de corrida, vitrine de calçado
- **Nunca parece com:** página com gradiente, cartões com sombra macia, marca pastel

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FFFFFF` | o branco que carrega todas as páginas. |
| surface | `--ds-surface` | `#F5F5F5` | o cinza de estúdio, fundo de toda foto de produto, do botão secundário e do campo de busca. É o "palco" da marca. |
| surface-2 | `--ds-surface-2` | `#E5E5E5` | o fio interno embaixo de barras fixas e faixas de aba. |
| text | `--ds-text` | `#111111` | o preto da marca, que também é o botão, o filtro ativo e a placa. 18,9:1. |
| text-muted | `--ds-text-muted` | `#707072` | subtítulo de categoria, links do rodapé, metadados. 4,94:1 no branco, 4,53:1 no cinza de estúdio. |
| accent | `--ds-accent` | `#111111` | o botão é preto, sempre, com rótulo branco. Como texto (`accent-text`) também é preto. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | o botão é preto, sempre, com rótulo branco. Como texto (`accent-text`) também é preto. |
| accent-text | `--ds-accent-text` | `#111111` | Links e destaque em texto. |
| focus | `--ds-focus` | `#111111` | anel preto, a marca não usa cor de foco. |
| line | `--ds-line` | `#CACACB` | o fio de 1 px entre linhas de filtro, colunas de rodapé e acordeões. |
| line-strong | `--ds-line-strong` | `#707072` | a referência usa `#9E9EA0` (pedra) para texto mínimo, mas ele mede 2,67:1; borda de campo usa o cinza de metadado, 4,94:1. |
| success | `--ds-success` | `#007D48` | os semânticos da referência. |
| danger | `--ds-danger` | `#D30005` | os semânticos da referência. |
| warning | `--ds-warning` | `#c47f08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#111111` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#D30005` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#007D48` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#1151FF` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#ED1AA0` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Anton | `clamp(3.25rem, 1.7rem + 6.2vw, 6rem)` | 400 | 0.92 | -0.005em | uppercase |
| Título de seção (`headline`) | Instrument Sans | `clamp(1.5rem, 1.25rem + 0.9vw, 2rem)` | 500 | 1.2 | 0 | none |
| Título (`title`) | Instrument Sans | `clamp(1.125rem, 1rem + 0.5vw, 1.5rem)` | 500 | 1.2 | 0 | none |
| Corpo (`body`) | Instrument Sans | `1rem` | 400 | 1.5 | normal | none |
| Corpo pequeno (`body-sm`) | Instrument Sans | `0.875rem` | 400 | 1.5 | normal | none |
| Rótulo (`label`) | Instrument Sans | `0.875rem` | 500 | 1.5 | 0 | none |

## Forma, espaço e movimento

- **Raios:** sm `0px`, md `18px`, lg `24px`, pílula `30px`
- **Borda:** `1px`
- **Sombras:** elevada `none`; sobreposição `0 8px 24px rgb(var(--ds-text-rgb) / .12)`
- **Seção:** `56px` (no celular `32px`); largura máxima `1440px`; margem lateral `clamp(20px, 3.4vw, 48px)`; vão entre cartões `12px`
- **Curvas:** saída `cubic-bezier(.2,.8,.2,1)`; entrada e saída `cubic-bezier(.7,0,.3,1)`
- **Durações:** hover `180ms`, toque `100ms`, revelação `600ms`, entrada `900ms`, escalonamento `50ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-pill)` | `15px 30px` | - |
| Botão secundário | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `15px 30px` | `none` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `24px` | `none` |
| Campo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-lg)` | `10px 18px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `4px 12px` | `1px solid var(--ds-line)` |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `6px 0` | `1px solid var(--ds-surface-2)` |

## Faça

- a manchete condensada só no hero e nas placas de campanha.
- produto sempre sobre `#F5F5F5`, cantos retos, sem padding em volta da foto.
- uma pílula preta por tela; a segunda ação vira cinza ou branca.

## Não faça

- sombra, gradiente, cartão arredondado, botão quadrado.
- vermelho fora do preço com desconto; cores de coleção fora de bolinhas e placas.
- sublinhar qualquer coisa que não seja link de texto ou a aba ativa.

## Tom de voz

Imperativo, curto, físico. Manchetes de duas a quatro palavras em caixa alta ("CORRA MAIS LONGE", "FEITO PARA O TREINO"), sem ponto. Interface seca: "Comprar", "Adicionar à sacola", "Ver todos". Números sem enfeite ("R$ 799,99", "-30%"), preço antigo riscado. Sem adjetivos de luxo, sem exclamação. Nenhum slogan ou frase de campanha da marca de referência.

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="nike" data-mw-mode="light" data-mw-material="flat" data-mw-em="none">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Anton:wght@400&family=Instrument+Sans:wght@400;500&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=nike&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=nike&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/nike/DESIGN.md (licença MIT). Usado: papéis de cor (preto, branco, cinza de estúdio, escada de cinzas, vermelho de promoção, verde, azul, rosa), hierarquia tipográfica e a dupla manchete condensada e grotesca de interface, raios, espaçamento, ausência de sombra, placa de campanha e componentes

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.
