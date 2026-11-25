# Clay (`clay`)

> Creme quente com cartões de cor chapada em lavanda, pêssego e ocre, títulos arredondados de tracking fechado e formas de argila em 3D por trás do produto.

**Estilo de marca.** Este sistema recria o visual da marca Clay como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (Clay) |
| Família | Lúdico |
| Tags | creme, cartões-coloridos, argila, arredondada, claro |
| Modos | padrão claro; não tem modo alternativo |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Elástico |
| Destaque nos títulos | Marca-texto |
| Fontes | Rubik (display; pesos 500); Inter (body; pesos 400, 600) |

## Caráter

Clay. SaaS de dados com cara de massinha. Canvas creme, botões pretos de 12 px de canto, títulos arredondados de peso médio com tracking fechado e cartões de cor chapada (lavanda, pêssego, ocre, teal) cercados de formas de argila em 3D.

- **Palavras-chave:** caloroso, artesanal, colorido
- **Parece com:** site de ferramenta de vendas com ilustração de massinha, painel de dados num cartão pêssego, livro infantil com planilha
- **Nunca parece com:** 

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FFFAF0` | creme quente, inegociável. **surface `#F5F0E0`**: cartão creme de depoimento e cartão de baixa ênfase. **surface-2 `#EBE6D6`**: creme forte para faixas de ênfase. |
| surface | `--ds-surface` | `#F5F0E0` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#EBE6D6` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#0A0A0A` | o cinza do texto corrido da referência, usado aqui como secundário porque precisa ler também sobre os cartões coloridos (5,2:1 na lavanda, 6,2:1 no ocre). O `#6A6A6A` da referência fica para migalha de pão e rodapé, só sobre o creme. |
| text-muted | `--ds-text-muted` | `#3A3A3A` | o cinza do texto corrido da referência, usado aqui como secundário porque precisa ler também sobre os cartões coloridos (5,2:1 na lavanda, 6,2:1 no ocre). O `#6A6A6A` da referência fica para migalha de pão e rodapé, só sobre o creme. |
| accent | `--ds-accent` | `#0A0A0A` | o CTA é preto, como na referência; **accent-text** também. **focus `#F24984`**: o rosa da marca, escurecido um passo (3,3:1), dá o anel de foco. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | o CTA é preto, como na referência; **accent-text** também. **focus `#F24984`**: o rosa da marca, escurecido um passo (3,3:1), dá o anel de foco. |
| accent-text | `--ds-accent-text` | `#0A0A0A` | Links e destaque em texto. |
| focus | `--ds-focus` | `#F24984` | Anel de foco do teclado. |
| line | `--ds-line` | `#E5E5E5` | fio de cartão e de campo. **line-strong `#8A8A8A`**: borda de campo; o `#9A9A9A` da referência mede 2,7:1 e escureceu o menor passo para 3,3:1. |
| line-strong | `--ds-line-strong` | `#8A8A8A` | Bordas de campos e controles. |
| success | `--ds-success` | `#1DA750` | Sucesso. |
| danger | `--ds-danger` | `#EF4444` | Erro. |
| warning | `--ds-warning` | `#bf7c08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#1A3A3A` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#F24984` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#9182BB` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#A88636` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#E46051` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Rubik | `clamp(2.75rem, 1.4rem + 4.4vw, 4.5rem)` | 500 | 1 | -0.035em | none |
| Título de seção (`headline`) | Rubik | `clamp(2.125rem, 1.5rem + 2vw, 3.5rem)` | 500 | 1.05 | -0.035em | none |
| Título (`title`) | Inter | `clamp(1.125rem, 1rem + 0.4vw, 1.375rem)` | 600 | 1.3 | -0.012em | none |
| Corpo (`body`) | Inter | `1rem` | 400 | 1.55 | normal | none |
| Corpo pequeno (`body-sm`) | Inter | `0.875rem` | 400 | 1.55 | normal | none |
| Rótulo (`label`) | Inter | `0.75rem` | 600 | 1.4 | 0.125em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `8px`, md `12px`, lg `24px`, pílula `9999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 12px 28px -14px rgb(var(--ds-text-rgb) / .22)`; sobreposição `0 24px 60px -20px rgb(var(--ds-text-rgb) / .25)`
- **Seção:** `96px` (no celular `64px`); largura máxima `1280px`; margem lateral `clamp(16px, 4vw, 48px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.65,0,.35,1)`
- **Durações:** hover `220ms`, toque `100ms`, revelação `800ms`, entrada `1100ms`, escalonamento `80ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-md)` | `12px 20px` | - |
| Botão secundário | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-md)` | `12px 20px` | `1px solid var(--ds-line)` |
| Cartão | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-lg)` | `32px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-md)` | `12px 16px` | `1px solid var(--ds-line-strong)` |
| Selo | `#A4D4C5` | `var(--ds-text)` | `var(--ds-radius-pill)` | `4px 12px` | - |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `10px 0` | `1px solid var(--ds-background)` |

## Faça

- creme em toda a página, inclusive no rodapé.
- alterne as cores dos cartões e ponha um pedaço da interface dentro de cada um.
- títulos em Rubik 500 com tracking fechado; nunca negrito.
- a página leva o nome e a marca do usuário, com o nome dele na navegação e no rodapé.

## Não faça

- fundo cinza frio, rodapé escuro, sétima cor de cartão, duas cores iguais seguidas.
- texto branco sobre rosa, pêssego ou lavanda.

## Tom de voz

Tom de produto técnico que sorri: frases de 8 a 16 palavras, verbos de ação (enriquecer, encontrar, automatizar), um toque de humor por seção, nunca dois. Títulos curtos e concretos. Números em algarismo com contexto ("50 fontes de dados", "3x mais respostas"). Exemplos de CTA: "Começar grátis", "Ver como funciona", "Falar com vendas".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="clay" data-mw-mode="light" data-mw-material="flat" data-mw-em="highlight">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Rubik:wght@500&family=Inter:wght@400;600&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=clay&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=clay&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/clay/DESIGN.md (licença MIT). Usado: papéis de cor (creme, tintas, paleta de seis cartões), hierarquia tipográfica, escala de raios, espaçamento, componentes (botão de 12 px, cartões coloridos, cartão de produto, pílulas) e regras de uso

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.
