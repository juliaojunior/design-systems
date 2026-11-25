# Bugatti (`bugatti`)

> Preto puro, títulos em caixa alta de peso regular com letras muito abertas, corpo em serifa e legendas em mono espaçada. A pílula transparente de contorno branco é o único botão.

**Estilo de marca.** Este sistema recria o visual da marca Bugatti como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (Bugatti) |
| Família | Luxo |
| Tags | preto, monocromático, caixa-alta, serifa, escuro |
| Modos | padrão escuro; não tem modo alternativo |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Calmo |
| Destaque nos títulos | Sem destaque |
| Fontes | Saira Condensed (display; pesos 400); EB Garamond (body; pesos 400); IBM Plex Mono (mono; pesos 400) |

## Caráter

Bugatti. A austeridade mais radical do luxo automotivo. Preto puro, títulos em caixa alta de peso regular com letras muito abertas, corpo em serifa, botões e legendas em mono espaçada e uma pílula transparente de contorno branco. Nenhum ornamento.

- **Palavras-chave:** austero, engenhado, silencioso
- **Parece com:** catálogo de alta relojoaria, monografia de museu de design, convite de leilão
- **Nunca parece com:** luxo dourado, supercarro agressivo, landing com selo e brilho

## Cores, modo escuro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#000000` | preto puro em toda a página, sem modo claro. |
| surface | `--ds-surface` | `#141414` | cartões quase pretos, com fio de 1 px; nenhum salto de contraste. |
| surface-2 | `--ds-surface-2` | `#1F1F1F` | cartões quase pretos, com fio de 1 px; nenhum salto de contraste. |
| text | `--ds-text` | `#FFFFFF` | títulos e texto principal. O corpo longo pode usar `#CCCCCC`, o branco frio da marca (13,1:1). |
| text-muted | `--ds-text-muted` | `#999999` | datas, legendas, rodapé (7,4:1 no preto). |
| accent | `--ds-accent` | `#FFFFFF` | a marca não tem acento; a ação é o contorno branco. Na faixa final cheia, o rótulo é preto. |
| on-accent | `--ds-on-accent` | `#000000` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#C3D9F3` | Links e destaque em texto. |
| focus | `--ds-focus` | `#C3D9F3` | o azul-gelo dessaturado dos links, a única cor da marca (14,5:1 no preto). |
| line | `--ds-line` | `#262626` | o fio entre linhas de tabela e seções. **line-strong `#5A5A5A`**: o fio forte da marca, `#3A3A3A`, mede 1,85:1; para borda de campo, clareei até o primeiro cinza que passa de 3:1 (3,04:1). |
| line-strong | `--ds-line-strong` | `#5A5A5A` | Bordas de campos e controles. |
| success | `--ds-success` | `#5FA657` | Sucesso. |
| danger | `--ds-danger` | `#E0605A` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#FFFFFF` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#8C8C8C` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#7FA8D6` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#D4A017` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#5FA657` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Saira Condensed | `clamp(2.25rem, 1.2rem + 3.6vw, 4rem)` | 400 | 1.1 | 0.0625em | uppercase |
| Título de seção (`headline`) | Saira Condensed | `clamp(1.875rem, 1.3rem + 1.9vw, 3rem)` | 400 | 1.15 | 0.0625em | uppercase |
| Título (`title`) | Saira Condensed | `clamp(1.25rem, 1.15rem + 0.4vw, 1.5rem)` | 400 | 1.3 | 0.06em | uppercase |
| Corpo (`body`) | EB Garamond | `clamp(1.0625rem, 1rem + 0.2vw, 1.1875rem)` | 400 | 1.55 | 0 | none |
| Corpo pequeno (`body-sm`) | EB Garamond | `0.9375rem` | 400 | 1.5 | 0 | none |
| Rótulo (`label`) | IBM Plex Mono | `0.6875rem` | 400 | 1.4 | 0.18em | uppercase |
| Mono (`mono`) | IBM Plex Mono | `0.8125rem` | 400 | 1.5 | 0.04em | none |

## Forma, espaço e movimento

- **Raios:** sm `0px`, md `0px`, lg `0px`, pílula `9999px`
- **Borda:** `1px`
- **Sombras:** elevada `none`; sobreposição `0 0 0 1px rgb(var(--ds-line-rgb) / 1)`
- **Seção:** `120px` (no celular `72px`); largura máxima `1280px`; margem lateral `clamp(16px, 4vw, 40px)`; vão entre cartões `40px`
- **Curvas:** saída `cubic-bezier(.22,1,.36,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `300ms`, toque `100ms`, revelação `1000ms`, entrada `1400ms`, escalonamento `100ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `transparent` | `var(--ds-text)` | `var(--ds-radius-pill)` | `14px 32px` | `1px solid var(--ds-text)` |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-pill)` | `14px 32px` | `1px solid var(--ds-line-strong)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `24px` | `1px solid var(--ds-line)` |
| Campo | `transparent` | `var(--ds-text)` | `var(--ds-radius-sm)` | `12px 14px` | `1px solid var(--ds-line-strong)` |
| Selo | `transparent` | `var(--ds-text-muted)` | `var(--ds-radius-sm)` | `4px 0` | - |
| Navegação | `transparent` | `var(--ds-text)` | - | `14px 0` | `none` |

## Faça

- fotografia de ponta a ponta do produto do usuário, muito espaço preto, uma frase e uma pílula.
- títulos em caixa alta com 2 a 4 px de tracking; serifa no texto; mono em botão e legenda.
- peso 400 em tudo e 120 px entre seções.

## Não faça

- qualquer cor de acento além do azul-gelo dos links; botão cheio; negrito; raio fora do botão.
- apertar o tracking dos títulos ou o espaço entre seções; misturar as funções das três famílias.

## Tom de voz

Prosa de monografia: frases completas de 12 a 20 palavras no texto corrido, título de 2 a 5 palavras em caixa alta, registro culto e calmo, sem exclamação e sem superlativo. Datas e números por extenso no formato longo ("12 de novembro de 2026", "1.600 cv", "edição de 99 unidades"). Legendas e CTAs em poucas palavras, que viram mono em caixa alta: "Descobrir", "Explorar a coleção", "Agendar uma visita".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="bugatti" data-mw-mode="dark" data-mw-material="flat" data-mw-em="none">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Saira+Condensed:wght@400&family=EB+Garamond:wght@400&family=IBM+Plex+Mono:wght@400&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=bugatti&mode=dark` (guia de estilo) e `design-systems/_specimen/index.html?ds=bugatti&mode=dark` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/bugatti/DESIGN.md (licença MIT). Usado: paleta monocromática (preto, superfícies #0D0D0D a #1F1F1F, fios, brancos e cinzas de texto, azul-gelo de link, semânticos), hierarquia tipográfica de três famílias (display em caixa alta de 64/48/32 px a 400 com 2 a 4 px de tracking, corpo serifado de 16 px, mono de 11 a 14 px com 2 a 2,5 px), substitutos OFL sugeridos, raio binário (0 e pílula), ritmo de 120 px, botão transparente em pílula

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.
