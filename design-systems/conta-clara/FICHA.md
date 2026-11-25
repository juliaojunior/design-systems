# Conta Clara (`conta-clara`)

> Dinheiro em linguagem simples. Verde-floresta, lima de marca-texto e números grandes.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Finanças |
| Tags | banco, lima, amigável, claro, simples |
| Modos | padrão claro; alternativo escuro |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Elástico |
| Destaque nos títulos | Marca-texto |
| Fontes | Onest (display; pesos 400, 600, 700) |

## Caráter

Conta Clara. Dinheiro em linguagem simples. Branco, verde-floresta e um lima de marca-texto que aponta o que importa, para apps de conta, cartão, crédito, cashback e educação financeira que falam com qualquer pessoa.

- **Palavras-chave:** amigável, direto, honesto
- **Parece com:** app de conta digital, cartão sem anuidade, programa de cashback, curso de educação financeira
- **Nunca parece com:** banco de mármore, corretora escura, fintech com gradiente roxo, folheto de empréstimo com asterisco

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FFFFFF` | branco, porque o lima só acende sobre branco ou sobre verde-escuro. |
| surface | `--ds-surface` | `#F2F5EE` | verde-papel dos cartões. **surface-2 `#E4EBDE`**: campos rebaixados, trilhos de progresso. |
| surface-2 | `--ds-surface-2` | `#E4EBDE` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#0F2A1D` | verde-floresta, 15,3:1 no branco. **text-muted `#475A4E`**: 7,4:1. |
| text-muted | `--ds-text-muted` | `#475A4E` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#B8F171` | lima. Só como preenchimento: botão principal, selo, marca-texto, com texto verde-floresta por cima (11,6:1). Lima nunca vira texto nem traço sobre branco. |
| on-accent | `--ds-on-accent` | `#0F2A1D` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#2A6A46` | o verde da marca quando vira link ou palavra colorida, 6,5:1. |
| focus | `--ds-focus` | `#2A6A46` | Anel de foco do teclado. |
| line | `--ds-line` | `#DDE4D7` | fios e bordas de campo (4,0:1). |
| line-strong | `--ds-line-strong` | `#75837A` | fios e bordas de campo (4,0:1). |
| success | `--ds-success` | `#2A7A4E` | Sucesso. |
| danger | `--ds-danger` | `#C4303F` | Erro. |
| warning | `--ds-warning` | `#c17d08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#2A7A4E` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#2F5FC4` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#C8512A` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#8146B8` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#8F6A00` | Gráficos: série 5. |

## Cores, modo escuro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#0C1F16` | Fundo da página. |
| surface | `--ds-surface` | `#13291E` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#1B3528` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#F1F6EC` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#A9BBAA` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#B8F171` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#0F2A1D` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#B8F171` | Links e destaque em texto. |
| focus | `--ds-focus` | `#B8F171` | Anel de foco do teclado. |
| line | `--ds-line` | `#22402F` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#62806B` | Bordas de campos e controles. |
| success | `--ds-success` | `#7EE08F` | Sucesso. |
| danger | `--ds-danger` | `#FF8A8A` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#B8F171` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#7FA4FF` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#FF9466` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#D29BFF` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#F2CF5B` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Onest | `clamp(2.75rem, 1.4rem + 5.4vw, 5.75rem)` | 700 | 1 | -0.035em | none |
| Título de seção (`headline`) | Onest | `clamp(2rem, 1.3rem + 2.6vw, 3.5rem)` | 700 | 1.05 | -0.03em | none |
| Título (`title`) | Onest | `clamp(1.2rem, 1.05rem + 0.6vw, 1.5rem)` | 600 | 1.25 | -0.01em | none |
| Corpo (`body`) | Onest | `clamp(1.0625rem, 1rem + 0.25vw, 1.1875rem)` | 400 | 1.6 | normal | none |
| Corpo pequeno (`body-sm`) | Onest | `0.9375rem` | 400 | 1.55 | normal | none |
| Rótulo (`label`) | Onest | `0.8125rem` | 600 | 1.3 | 0.01em | none |

## Forma, espaço e movimento

- **Raios:** sm `12px`, md `20px`, lg `28px`, pílula `999px`
- **Borda:** `1.5px`
- **Sombras:** elevada `0 12px 32px -12px rgb(10 34 22 / .2)`; sobreposição `0 30px 80px -20px rgb(10 34 22 / .3)`
- **Seção:** `112px` (no celular `64px`); largura máxima `1160px`; margem lateral `clamp(16px, 5vw, 48px)`; vão entre cartões `16px`
- **Curvas:** saída `cubic-bezier(.22,1,.36,1)`; entrada e saída `cubic-bezier(.65,0,.35,1)`
- **Durações:** hover `180ms`, toque `100ms`, revelação `600ms`, entrada `900ms`, escalonamento `60ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-pill)` | `15px 28px` | - |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-pill)` | `14px 26px` | `1.5px solid var(--ds-text)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `28px` | `none` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `15px 16px` | `1.5px solid var(--ds-line-strong)` |
| Selo | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-pill)` | `5px 12px` | - |
| Navegação | `rgb(var(--ds-background-rgb) / .9)` | `var(--ds-text)` | - | `14px 0` | `1px solid var(--ds-line)` |

## Faça

- escreva números completos e sem asterisco.
- um marca-texto por título, no máximo.
- use o lima só como fundo, com texto verde-floresta por cima.

## Não faça

- lima como texto, ícone ou traço sobre branco (1,3:1).
- jargão ("spread", "CET") sem explicar ao lado.
- verde e vermelho sem sinal e sem palavra.

## Tom de voz

Simples, próxima, sem jargão, frases de até 15 palavras. Tu nunca; você sempre. CTAs: "Abrir minha conta grátis", "Ver as tarifas", "Simular meu limite".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="conta-clara" data-mw-mode="light" data-mw-material="flat" data-mw-em="highlight">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Onest:wght@400;600;700&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=conta-clara&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=conta-clara&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.
