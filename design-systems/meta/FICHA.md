# Meta (`meta`)

> Vitrine de tecnologia no branco. Pílulas pretas, cartões de 32 px de canto, sans geométrica amigável e o azul-cobalto na compra e na palavra em destaque.

**Estilo de marca.** Este sistema recria o visual da marca Meta como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (Meta) |
| Família | Minimalista |
| Tags | branco, pílula, cobalto, cartão-arredondado, claro |
| Modos | padrão claro; não tem modo alternativo |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Calmo |
| Destaque nos títulos | Cor de destaque |
| Fontes | Plus Jakarta Sans (body; pesos 400, 500, 700) |

## Caráter

Meta. Vitrine de hardware no branco. Pílulas pretas para o marketing, azul-cobalto para a compra, cartões de 32 px de canto com fio suave e uma sans geométrica amigável de peso médio nos títulos.

- **Palavras-chave:** amigável, limpo, comercial
- **Parece com:** loja de óculos e headsets, página de produto com configurador, vitrine de lançamento
- **Nunca parece com:** 

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FFFFFF` | a página e o cartão. **surface `#F1F4F7`** (nuvem): miniatura de produto, cartão de garantia, campo de busca. **surface-2 `#DEE3E9`**: o fio suave como preenchimento. |
| surface | `--ds-surface` | `#F1F4F7` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#DEE3E9` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#0A1317` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#5D6C7B` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#0064E0` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#0064E0` | Links e destaque em texto. |
| focus | `--ds-focus` | `#1876F2` | o azul de controle selecionado, 4,3:1. |
| line | `--ds-line` | `#DEE3E9` | fio de cartão, rodapé e divisor. **line-strong `#8595A4`** (pedra): borda de campo. A referência usa `#CED0D4` no campo, que mede 1,5:1; o fio sobe para a pedra da própria paleta, o menor passo que chega a 3:1. |
| line-strong | `--ds-line-strong` | `#8595A4` | Bordas de campos e controles. |
| success | `--ds-success` | `#31A24C` | "Em estoque" e erro de formulário. O amarelo promocional `#F7B928` só pinta faixa de oferta, com texto escuro. |
| danger | `--ds-danger` | `#E41E3F` | "Em estoque" e erro de formulário. O amarelo promocional `#F7B928` só pinta faixa de oferta, com texto escuro. |
| warning | `--ds-warning` | `#c17d08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#0064E0` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#A121CE` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#31A14C` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#E41E3F` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#5D6C7B` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Plus Jakarta Sans | `clamp(2.75rem, 1.6rem + 3.8vw, 4.5rem)` | 500 | 1.14 | 0em | none |
| Título de seção (`headline`) | Plus Jakarta Sans | `clamp(1.875rem, 1.4rem + 1.6vw, 2.5rem)` | 500 | 1.22 | 0em | none |
| Título (`title`) | Plus Jakarta Sans | `clamp(1.25rem, 1.15rem + 0.4vw, 1.5rem)` | 500 | 1.25 | 0em | none |
| Corpo (`body`) | Plus Jakarta Sans | `1rem` | 400 | 1.5 | -0.01em | none |
| Corpo pequeno (`body-sm`) | Plus Jakarta Sans | `0.875rem` | 400 | 1.43 | -0.01em | none |
| Rótulo (`label`) | Plus Jakarta Sans | `0.875rem` | 700 | 1.43 | -0.01em | none |

## Forma, espaço e movimento

- **Raios:** sm `8px`, md `16px`, lg `32px`, pílula `100px`
- **Borda:** `1px`
- **Sombras:** elevada `0 1px 4px rgb(20 22 26 / .3)`; sobreposição `0 18px 48px -12px rgb(20 22 26 / .28)`
- **Seção:** `80px` (no celular `48px`); largura máxima `1280px`; margem lateral `clamp(16px, 3.5vw, 48px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.65,0,.35,1)`
- **Durações:** hover `200ms`, toque `100ms`, revelação `700ms`, entrada `1000ms`, escalonamento `60ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-text)` | `var(--ds-background)` | `var(--ds-radius-pill)` | `14px 30px` | - |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-pill)` | `12px 28px` | `2px solid var(--ds-text)` |
| Cartão | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-lg)` | `32px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `12px` | `1px solid var(--ds-line-strong)` |
| Selo | `rgb(0 145 255 / .15)` | `#0457CB` | `var(--ds-radius-pill)` | `4px 12px` | - |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `10px 0` | `1px solid var(--ds-line)` |

## Faça

- pílula preta no marketing e cobalto só na compra; um azul por tela.
- canto de 32 px em cartão de foto e 100 px em todo botão.
- títulos em 500 e corpo em 400 com o tracking negativo de -0,01 em.
- a página leva o nome e a marca do usuário, com o nome dele na navegação e no rodapé.

## Não faça

- botão retangular, cartão de foto sem raio, sombra pesada em cartão de marketing.
- cor nova além do cobalto e do roxo; os tons pastel ficam no fundo da vitrine.

## Tom de voz

Tom de vitrine otimista e claro: frases de 6 a 14 palavras, segunda pessoa, benefício antes da especificação. Títulos de seção curtos e afirmativos. Preço com centavos e condição juntos ("R$ 129,90/mês", "até 12x sem juros"), prazos em número ("entrega em 2 dias", "30 dias para devolver"). Exemplos de CTA: "Comprar agora", "Configurar o seu", "Saiba mais".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="meta" data-mw-mode="light" data-mw-material="flat" data-mw-em="accent">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;700&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=meta&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=meta&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/meta/DESIGN.md (licença MIT). Usado: papéis de cor (cobalto, tintas, aço, fios, estados), hierarquia tipográfica, escala de raios, espaçamento, componentes (pílula preta, pílula cobalto, contorno de 2 px, cartões, campo, selo) e regras de uso

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.
