# Cohere (`cohere`)

> Branco austero, títulos enormes de desenho quase monoespaçado e pílula quase preta. Faixas em verde-escuro profundo seguram o produto.

**Estilo de marca.** Este sistema recria o visual da marca Cohere como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (Cohere) |
| Família | Institucional |
| Tags | claro, sans, mono, verde-escuro, empresarial |
| Modos | padrão claro; não tem modo alternativo |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Calmo |
| Destaque nos títulos | Sem destaque |
| Fontes | Space Grotesk (display; pesos 400); Inter Tight (body; pesos 400, 500); Space Mono (mono; pesos 400) |

## Caráter

Cohere. Branco editorial e austero, títulos enormes de desenho quase monoespaçado, botão em pílula quase preta e faixas inteiras em verde-escuro profundo onde o produto aparece.

- **Palavras-chave:** contido, corporativo, pesquisa
- **Parece com:** relatório de laboratório de IA para empresas, console de operações, publicação técnica bem editada
- **Nunca parece com:** landing colorida de app de consumo, página com gradiente saturado na interface, painel neon

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#ffffff` | a tela padrão. O branco é sinal de confiança, com grandes intervalos vazios. |
| surface | `--ds-surface` | `#eeece7` | a pedra morna dos cartões de produto e modelo. **surface-2 `#edfce9`**: o verde-pálido das seções da linha de agentes. |
| surface-2 | `--ds-surface-2` | `#edfce9` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#212121` | tinta, 16,1:1 no branco e 13,6:1 na pedra. **text-muted `#616161`**: o cinza de corpo secundário da referência, 5,3:1 na pedra. |
| text-muted | `--ds-text-muted` | `#616161` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#17171c` | o quase preto do botão em pílula, com rótulo branco (17,9:1). Link e accent-text também em `#17171c`: a referência deixa quase todo link em tinta, sublinhado. |
| on-accent | `--ds-on-accent` | `#ffffff` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#17171c` | Links e destaque em texto. |
| focus | `--ds-focus` | `#4c6ee6` | o azul de foco da referência, 4,49:1 no branco. |
| line | `--ds-line` | `#d9d9dd` | o fio das listas de pesquisa e divisores. **line-strong `#93939f`**: o cinza "muted slate" da referência, 3,04:1 no branco, para bordas de campo. |
| line-strong | `--ds-line-strong` | `#93939f` | Bordas de campos e controles. |
| success | `--ds-success` | `#1f7a4d` | a referência só traz o vermelho; o verde é da família do verde-escuro, 4,5:1 na pedra. |
| danger | `--ds-danger` | `#b30000` | a referência só traz o vermelho; o verde é da família do verde-escuro, 4,5:1 na pedra. |
| warning | `--ds-warning` | `#bc7a08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#1863dc` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#003c33` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#e25d40` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#9b60aa` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#75758a` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Space Grotesk | `clamp(3rem, 1.2rem + 5.6vw, 6rem)` | 400 | 1 | -0.02em | none |
| Título de seção (`headline`) | Inter Tight | `clamp(2.25rem, 1.5rem + 2.4vw, 3.75rem)` | 400 | 1.05 | -0.02em | none |
| Título (`title`) | Inter Tight | `clamp(1.25rem, 1.1rem + 0.5vw, 1.5rem)` | 400 | 1.3 | 0 | none |
| Corpo (`body`) | Inter Tight | `1rem` | 400 | 1.5 | normal | none |
| Corpo pequeno (`body-sm`) | Inter Tight | `0.875rem` | 400 | 1.4 | normal | none |
| Rótulo (`label`) | Space Mono | `0.8125rem` | 400 | 1.4 | 0.04em | uppercase |
| Mono (`mono`) | Space Mono | `0.875rem` | 400 | 1.5 | normal | none |

## Forma, espaço e movimento

- **Raios:** sm `4px`, md `8px`, lg `22px`, pílula `32px`
- **Borda:** `1px`
- **Sombras:** elevada `0 8px 24px rgb(var(--ds-accent-rgb) / .08)`; sobreposição `0 24px 64px rgb(var(--ds-accent-rgb) / .16)`
- **Seção:** `96px` (no celular `64px`); largura máxima `1240px`; margem lateral `clamp(16px, 4vw, 40px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.22,1,.36,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `200ms`, toque `100ms`, revelação `800ms`, entrada `1100ms`, escalonamento `60ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-pill)` | `12px 24px` | - |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-pill)` | `12px 24px` | `1px solid var(--ds-accent)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `32px` | `none` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `12px 16px` | `1px solid var(--ds-line-strong)` |
| Selo | `transparent` | `var(--ds-text)` | `var(--ds-radius-md)` | `4px 12px` | `1px solid #ff7759` |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `14px 0` | `none` |

## Faça

- branco como padrão e faixas inteiras em verde-escuro ou azul-noite para o produto.
- pílula quase preta no botão principal e link sublinhado na ação secundária.
- 22 px nos cartões de mídia; deixe a mídia trazer a cor.
- coral só em chips de categoria e marcadores pequenos; azul só em links editoriais.

## Não faça

- coral ou azul como superfície larga, gradiente saturado como fundo de interface, sombra pesada.
- um cartão para tudo; linhas com fio e espaço vazio também organizam.

## Tom de voz

Frases curtas e medidas, de registro corporativo sem jargão, sem exclamação. Uma promessa grande no título; o resto prova com fatos de operação, segurança e escala. Números em algarismos com unidade ("99,9%", "3 regiões"), datas por extenso nas listas. Chamadas sóbrias: "Agendar uma demonstração", "Ver a plataforma", "Falar com vendas".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="cohere" data-mw-mode="light" data-mw-material="flat" data-mw-em="none">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400&family=Inter+Tight:wght@400;500&family=Space+Mono:wght@400&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=cohere&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=cohere&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/cohere/DESIGN.md (licença MIT). Usado: papéis de cor (branco, pedra, quase preto, verde-escuro, azul de ação, coral, violeta e cinzas), hierarquia tipográfica, raios, espaçamento e anatomia dos componentes; a faixa verde-escura e o cartão de mídia de 22 px do motivo

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.
