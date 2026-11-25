# Mercado (`mercado`)

> Terminal de mercado escuro e denso. Números em mono, direção em verde e vermelho, ação em âmbar.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Finanças |
| Tags | terminal, dados, denso, escuro, cotações |
| Modos | padrão escuro; não tem modo alternativo |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Parado |
| Destaque nos títulos | Cor de destaque |
| Fontes | Fira Sans Condensed (display; pesos 400, 500, 700); Fira Code (mono; pesos 400, 500) |

## Caráter

Mercado. Terminal de mercado escuro e denso. Painéis colados, números em mono, verde e vermelho só para direção e um âmbar para a ação, para corretoras, análise de dados, cripto séria, energia e qualquer produto que vende informação ao vivo.

- **Palavras-chave:** denso, exato, ao vivo
- **Parece com:** plataforma de investimento, painel de energia, monitor de logística, ferramenta de análise de dados
- **Nunca parece com:** cassino de cripto com neon, app de banco amigável, revista de economia

## Cores, modo escuro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#0A0E14` | grafite com um toque de azul, para longas horas de tela. |
| surface | `--ds-surface` | `#10161F` | painéis e linhas alternadas de tabela, separados por `line`. |
| surface-2 | `--ds-surface-2` | `#171F2A` | painéis e linhas alternadas de tabela, separados por `line`. |
| text | `--ds-text` | `#E6EDF3` | 16,4:1. **text-muted `#9AA6B4`**: horários, rótulos de eixo e tickers secundários, 7,8:1. |
| text-muted | `--ds-text-muted` | `#9AA6B4` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#F5B83D` | âmbar. A cor neutra de ação ("Abrir conta", "Testar grátis"), para que o botão nunca pareça compra nem venda. Rótulo grafite a 10,9:1. |
| on-accent | `--ds-on-accent` | `#0A0E14` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#F5B83D` | Links e destaque em texto. |
| focus | `--ds-focus` | `#6CB8FF` | azul, distinto do âmbar e das cores de direção. |
| line | `--ds-line` | `#1E2732` | fios de painel e bordas de campo (3,8:1). |
| line-strong | `--ds-line-strong` | `#646F80` | fios de painel e bordas de campo (3,8:1). |
| success | `--ds-success` | `#26D07C` | Sucesso. |
| danger | `--ds-danger` | `#FF4D5E` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#26D07C` | alta e baixa. Sempre com seta e sinal, nunca só a cor. **data-3 a data-5**: âmbar, azul e lilás para séries neutras (volume, média, índice). |
| data-2 | `--ds-data-2` | `#FF4D5E` | alta e baixa. Sempre com seta e sinal, nunca só a cor. **data-3 a data-5**: âmbar, azul e lilás para séries neutras (volume, média, índice). |
| data-3 | `--ds-data-3` | `#F5B83D` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#4FA8FF` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#B98CFF` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Fira Sans Condensed | `clamp(2.5rem, 1.2rem + 5.2vw, 5.5rem)` | 700 | 0.95 | -0.015em | none |
| Título de seção (`headline`) | Fira Sans Condensed | `clamp(1.75rem, 1.2rem + 2vw, 2.75rem)` | 700 | 1.05 | -0.01em | none |
| Título (`title`) | Fira Sans Condensed | `clamp(1.1rem, 1rem + 0.4vw, 1.3rem)` | 500 | 1.2 | normal | none |
| Corpo (`body`) | Fira Sans Condensed | `clamp(1rem, 0.97rem + 0.15vw, 1.0625rem)` | 400 | 1.5 | normal | none |
| Corpo pequeno (`body-sm`) | Fira Sans Condensed | `0.875rem` | 400 | 1.4 | normal | none |
| Rótulo (`label`) | Fira Code | `0.6875rem` | 500 | 1.3 | 0.06em | uppercase |
| Mono (`mono`) | Fira Code | `0.8125rem` | 400 | 1.45 | normal | none |

## Forma, espaço e movimento

- **Raios:** sm `0px`, md `2px`, lg `4px`, pílula `2px`
- **Borda:** `1px`
- **Sombras:** elevada `0 0 0 1px #2B3542, 0 16px 40px rgb(0 0 0 / .55)`; sobreposição `0 0 0 1px #3A4555, 0 24px 64px rgb(0 0 0 / .7)`
- **Seção:** `96px` (no celular `56px`); largura máxima `1360px`; margem lateral `clamp(12px, 2.5vw, 32px)`; vão entre cartões `16px`
- **Curvas:** saída `cubic-bezier(.2,0,0,1)`; entrada e saída `cubic-bezier(.4,0,.2,1)`
- **Durações:** hover `100ms`, toque `100ms`, revelação `450ms`, entrada `700ms`, escalonamento `30ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-pill)` | `12px 20px` | - |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-pill)` | `11px 19px` | `1px solid var(--ds-line-strong)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `20px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `11px 12px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `3px 8px` | - |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `10px 0` | `1px solid var(--ds-line)` |

## Faça

- verde e vermelho sempre com seta e sinal.
- mantenha número velho visível por 600 ms com um fundo de 8 % da cor de direção antes de trocar, para não cegar o leitor.
- alinhe todos os números à direita, em mono.

## Não faça

- cantos arredondados, sombras em painel, gradientes.
- animar valores de forma decorativa ou contar números em loop.
- botão principal verde ou vermelho.

## Tom de voz

Seca, técnica e exata. Números com fonte e horário. Sem promessa de ganho. CTAs: "Abrir conta", "Ver cotações ao vivo", "Testar a plataforma".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="mercado" data-mw-mode="dark" data-mw-material="flat" data-mw-em="accent">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Fira+Sans+Condensed:wght@400;500;700&family=Fira+Code:wght@400;500&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=mercado&mode=dark` (guia de estilo) e `design-systems/_specimen/index.html?ds=mercado&mode=dark` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- Open Design, sistema trading-terminal (github.com/nexu-io/open-design) (licença Apache-2.0). Usado: ideias de layout: painéis que dividem a mesma borda, cantos retos, nenhuma sombra, sinal de compra e venda sempre com ícone, transições de 100 a 150 ms

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.
