# Zapier (`zapier`)

> Creme quente, tinta café e laranja saturado no botão de 12 px; display geométrico cálido e fluxos de etapas ligados por linhas e nós laranja.

**Estilo de marca.** Este sistema recria o visual da marca Zapier como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (Zapier) |
| Família | Institucional |
| Tags | creme, laranja, café, automação, fluxos |
| Modos | padrão claro; não tem modo alternativo |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Preciso |
| Destaque nos títulos | Sem destaque |
| Fontes | Gabarito (display; pesos 500); Inter (body; pesos 400, 600) |

## Caráter

Zapier. Creme quente, tinta café e um laranja saturado na ação; display geométrico de proporções cálidas, cantos de 12 px em botões e cartões e fluxos de etapas ligados por linhas e nós.

- **Palavras-chave:** caloroso, confiável, prático
- **Parece com:** plataforma de automação, ferramenta de integração, software de operação para pequenas empresas
- **Nunca parece com:** painel neon, marca de luxo, revista editorial

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FFFEFB` | o creme quase branco. Nunca branco puro. |
| surface | `--ds-surface` | `#F8F4F0` | o creme dos cartões e das faixas. **surface-2 `#F0EAE3`**: um degrau mais quente, derivado da mesma escala, para o fio dos cartões e linhas alternadas. |
| surface-2 | `--ds-surface-2` | `#F0EAE3` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#201515` | o café profundo, 17,7:1. **text-muted `#605D52`**: o "body" da referência, 6,5:1. |
| text-muted | `--ds-text-muted` | `#605D52` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#FF4F00` | o laranja da ação. O rótulo creme `#FFFEFB` da referência mede 3,3:1 no laranja; para manter o laranja intacto, o rótulo passou a café `#201515` (5,4:1). |
| on-accent | `--ds-on-accent` | `#201515` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#C43D00` | o laranja como texto mede 3:1; o irmão mais escuro passa de 4,7:1 no creme dos cartões. |
| focus | `--ds-focus` | `#FF4F00` | 3,3:1 no fundo. |
| line | `--ds-line` | `#C5C0B1` | o "mute", divisor de listas e tabelas. **line-strong `#939084`**: o "body-mid", 3,2:1, para eixos e bordas. Campos usam o fio café inteiro, como na referência. |
| line-strong | `--ds-line-strong` | `#939084` | Bordas de campos e controles. |
| success | `--ds-success` | `#201515` | a marca não tem paleta semântica; sinais de status usam a tinta e o laranja escurecido. |
| danger | `--ds-danger` | `#A33600` | a marca não tem paleta semântica; sinais de status usam a tinta e o laranja escurecido. |
| warning | `--ds-warning` | `#c47f08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#FF4F00` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#201515` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#605D52` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#8A877B` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#A33600` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Gabarito | `clamp(2.5rem, 1.6rem + 3vw, 3.75rem)` | 500 | 1 | -0.005em | none |
| Título de seção (`headline`) | Gabarito | `clamp(2rem, 1.5rem + 1.6vw, 3rem)` | 500 | 1 | normal | none |
| Título (`title`) | Inter | `clamp(1.25rem, 1.1rem + 0.5vw, 1.5rem)` | 600 | 1.25 | -0.025em | none |
| Corpo (`body`) | Inter | `clamp(1rem, 0.94rem + 0.3vw, 1.125rem)` | 400 | 1.5 | normal | none |
| Corpo pequeno (`body-sm`) | Inter | `1rem` | 400 | 1.5 | normal | none |
| Rótulo (`label`) | Gabarito | `0.875rem` | 500 | 1.1 | 0.07em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `6px`, md `12px`, lg `12px`, pílula `9999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 8px 24px rgb(var(--ds-text-rgb) / .12)`; sobreposição `0 24px 64px rgb(var(--ds-text-rgb) / .2)`
- **Seção:** `96px` (no celular `64px`); largura máxima `1280px`; margem lateral `clamp(16px, 4vw, 24px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.22,1,.36,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `180ms`, toque `100ms`, revelação `650ms`, entrada `950ms`, escalonamento `60ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-md)` | `12px 24px` | - |
| Botão secundário | `var(--ds-text)` | `var(--ds-background)` | `var(--ds-radius-md)` | `12px 24px` | `none` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `24px` | `1px solid var(--ds-surface-2)` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `12px 16px` | `1px solid var(--ds-text)` |
| Selo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `6px 12px` | `1px solid var(--ds-line)` |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `12px 0` | `1px solid var(--ds-surface-2)` |

## Faça

- laranja em toda ação principal, café no texto e no par secundário, creme no chão.
- fluxos de etapas com nós e linhas para explicar o produto.
- a página leva o nome e a marca do usuário. Nunca o nome, o logotipo, o emblema, a mascote, os slogans, as fotos de produto ou os ícones da marca de referência.

## Não faça

- branco puro, preto puro ou cinza frio.
- botão em pílula; um segundo acento colorido.
- display em caixa alta ou com uma geométrica fria no lugar da cálida.
- tela de login, de pagamento ou de credenciais que imite a marca de referência.

## Tom de voz

Tom prático e caloroso, de quem resolve: frases de 8 a 16 palavras, voz ativa ("Automatize o trabalho repetitivo e volte para o que importa"). Botões com verbo e sem rodeio ("Comece grátis", "Ver integrações"). Números em algarismos ("40 integrações prontas", "5 minutos para configurar"). Sem exclamação.

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="zapier" data-mw-mode="light" data-mw-material="flat" data-mw-em="none">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Gabarito:wght@500&family=Inter:wght@400;600&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=zapier&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=zapier&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/zapier/DESIGN.md (licença MIT). Usado: paleta (laranja, creme, escala de neutros café), hierarquia tipográfica de duas famílias, raio de 12 px, componentes e a linguagem de fluxos de etapas

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.
