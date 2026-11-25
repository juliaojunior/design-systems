# Airtable (`airtable`)

> Branco editorial, tinta azul-quase-preta e títulos grotescos em peso regular; a cor vem de cartões em coral-ferrugem, verde-floresta e creme.

**Estilo de marca.** Este sistema recria o visual da marca Airtable como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (Airtable) |
| Família | Institucional |
| Tags | claro, grotesca, editorial, coral, dados |
| Modos | padrão claro; não tem modo alternativo |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Calmo |
| Destaque nos títulos | Sem destaque |
| Fontes | Archivo (display; pesos 400, 500) |

## Caráter

Airtable. Editorial sóbrio em branco e tinta azul-quase-preta, títulos grotescos em peso regular, botão escuro de cantos de 12 px e cartões de assinatura em coral-ferrugem, verde-floresta e creme.

- **Palavras-chave:** editorial, sóbrio, preciso
- **Parece com:** plataforma de dados e operação, ferramenta de equipe madura, relatório bem diagramado
- **Nunca parece com:** landing de startup com gradiente, loja colorida, painel neon

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FFFFFF` | a página. |
| surface | `--ds-surface` | `#F8FAFC` | cartões com abas e plano de preço em destaque. **surface-2 `#E0E2E6`**: a faixa cinza de chamada perto do rodapé. |
| surface-2 | `--ds-surface-2` | `#E0E2E6` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#181D26` | tinta e cor do botão, 16,9:1. **text-muted `#41454D`**: rodapé e legendas, 9,6:1. A referência usa `#333840` no corpo corrido; os dois são quase iguais. |
| text-muted | `--ds-text-muted` | `#41454D` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#181D26` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#1B61C9` | o azul de link, 5,8:1. **focus `#458FFF`**: a borda de campo em foco, 3,2:1. |
| focus | `--ds-focus` | `#458FFF` | Anel de foco do teclado. |
| line | `--ds-line` | `#DDDDDD` | fio de campos, tabelas e botão secundário. **line-strong `#8D929B`**: o "border-strong" `#9297A0` mede 2,9:1; desci um passo, para 3,1:1. |
| line-strong | `--ds-line-strong` | `#8D929B` | Bordas de campos e controles. |
| success | `--ds-success` | `#006400` | a referência não tem vermelho de erro; o coral faz esse papel. |
| danger | `--ds-danger` | `#AA2D00` | a referência não tem vermelho de erro; o coral faz esse papel. |
| warning | `--ds-warning` | `#c98208` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#1B61C9` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#AA2D00` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#2F8A5F` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#B07C1A` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#0A2E0E` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Archivo | `clamp(2.25rem, 1.6rem + 2vw, 3rem)` | 400 | 1.12 | -0.005em | none |
| Título de seção (`headline`) | Archivo | `clamp(1.75rem, 1.45rem + 1vw, 2.25rem)` | 400 | 1.2 | normal | none |
| Título (`title`) | Archivo | `clamp(1.25rem, 1.15rem + 0.4vw, 1.5rem)` | 400 | 1.35 | 0.005em | none |
| Corpo (`body`) | Archivo | `clamp(0.9375rem, 0.9rem + 0.15vw, 1rem)` | 400 | 1.5 | normal | none |
| Corpo pequeno (`body-sm`) | Archivo | `0.875rem` | 400 | 1.4 | normal | none |
| Rótulo (`label`) | Archivo | `0.875rem` | 500 | 1.35 | 0.01em | none |

## Forma, espaço e movimento

- **Raios:** sm `6px`, md `10px`, lg `12px`, pílula `9999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 1px 3px rgb(var(--ds-accent-text-rgb) / .28), 0 8px 24px rgb(var(--ds-text-rgb) / .1)`; sobreposição `0 24px 64px rgb(var(--ds-text-rgb) / .2)`
- **Seção:** `96px` (no celular `64px`); largura máxima `1280px`; margem lateral `clamp(16px, 4vw, 48px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `200ms`, toque `100ms`, revelação `800ms`, entrada `1050ms`, escalonamento `70ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-lg)` | `14px 24px` | `0 1px 3px rgb(var(--ds-accent-text-rgb) / .28)` |
| Botão secundário | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-lg)` | `14px 24px` | `1px solid var(--ds-line)` |
| Cartão | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-md)` | `24px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `12px 16px` | `1px solid var(--ds-line-strong)` |
| Selo | `#F5E9D4` | `var(--ds-text)` | `var(--ds-radius-sm)` | `4px 10px` | - |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `12px 0` | `1px solid var(--ds-line)` |

## Faça

- botão escuro, um por tela, com o secundário branco ao lado.
- hero só com tipografia e espaço; a cor entra nos cartões de assinatura das faixas seguintes.
- alterne branco, cartão de cor, branco, creme, escuro.
- a página leva o nome e a marca do usuário. Nunca o nome, o logotipo, o emblema, a mascote, os slogans, as fotos de produto ou os ícones da marca de referência.

## Não faça

- azul de link no botão, gradiente ou névoa no hero, título em negrito.
- pílula fora da página de preços; uma cor de assinatura nova.
- tela de login, de pagamento ou de credenciais que imite a marca de referência.

## Tom de voz

Frases completas e medidas, de 10 a 20 palavras, tom de consultor que conhece o assunto ("Organize a operação inteira numa base que a equipe entende"). Títulos em caixa de frase, sem ponto de exclamação. Números em algarismos e com contexto ("10 vezes mais rápido que a planilha", "R$ 49,90 por usuário/mês").

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="airtable" data-mw-mode="light" data-mw-material="flat" data-mw-em="none">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Archivo:wght@400;500&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=airtable&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=airtable&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/airtable/DESIGN.md (licença MIT). Usado: paleta (tinta, azul de link, cartões de assinatura coral, floresta, creme e tons de demonstração), hierarquia tipográfica em peso regular, raios, ritmo de seções e componentes

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.
