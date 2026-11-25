# Caderno (`caderno`)

> Folha pautada, letra de caneta e marca-texto. Ensina como um bom professor anota no quadro, sem bagunça.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Lúdico |
| Tags | manuscrito, pautado, marca-texto, educação, claro |
| Modos | padrão claro; não tem modo alternativo |
| Material | Papel: cartões como folhas: textura discreta, sombra curta, borda fina |
| Movimento | Calmo |
| Destaque nos títulos | Marca-texto |
| Fontes | Caveat (display; pesos 500, 700); Figtree (body; pesos 400, 600, 700) |

## Caráter

Caderno. Caderno de anotações. Folha pautada, títulos com letra de caneta, marca-texto amarelo e setas desenhadas à mão. Para cursos, mentorias, produtividade e marcas que ensinam.

- **Palavras-chave:** didático, próximo, anotado, organizado
- **Parece com:** caderno de um bom aluno, material de curso de idiomas, página de mentoria, diário de projeto
- **Nunca parece com:** rascunho sujo, página infantil de colorir, quadro-negro, template corporativo

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FDFBF3` | folha de caderno, levemente amarelada. |
| surface | `--ds-surface` | `#FFFFFF` | ficha branca solta sobre a folha. **surface-2 `#FFF4B8`**: bilhete adesivo amarelo para avisos, bônus e lembretes. |
| surface-2 | `--ds-surface-2` | `#FFF4B8` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#23232B` | grafite, 15:1 na folha. |
| text-muted | `--ds-text-muted` | `#5C5B66` | lápis, para apoio e legendas. |
| accent | `--ds-accent` | `#1F63D6` | azul-caneta. Botão principal, links (`accent-text #1D5AC4`), setas e círculos desenhados. Rótulo branco a 5,5:1. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#1D5AC4` | Links e destaque em texto. |
| focus | `--ds-focus` | `#1B2F9E` | tinta azul-escura, bem mais escura que o botão para o anel ler em volta dele. |
| line | `--ds-line` | `#CFE0F7` | a pauta azul-clara, decorativa, a cada 32 px. A margem vertical é um fio de 1,5 px em vermelho-claro `#E8857B`, também decorativo. |
| line-strong | `--ds-line-strong` | `#7F8CA8` | Bordas de campos e controles. |
| success | `--ds-success` | `#1F8A4C` | Sucesso. |
| danger | `--ds-danger` | `#D33A2E` | Erro. |
| warning | `--ds-warning` | `#c98208` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#1F63D6` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#D33A2E` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#1F8A4C` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#D9670F` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#8A4FD1` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Caveat | `clamp(3.25rem, 1.7rem + 6.4vw, 7.75rem)` | 700 | 0.94 | -0.01em | none |
| Título de seção (`headline`) | Caveat | `clamp(2.5rem, 1.6rem + 3.4vw, 4.5rem)` | 700 | 1 | normal | none |
| Título (`title`) | Figtree | `clamp(1.2rem, 1.06rem + 0.6vw, 1.5rem)` | 700 | 1.25 | -0.01em | none |
| Corpo (`body`) | Figtree | `clamp(1rem, 0.96rem + 0.2vw, 1.125rem)` | 400 | 1.75 | normal | none |
| Corpo pequeno (`body-sm`) | Figtree | `0.9375rem` | 400 | 1.6 | normal | none |
| Rótulo (`label`) | Figtree | `0.75rem` | 600 | 1.3 | 0.12em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `6px`, md `10px`, lg `16px`, pílula `999px`
- **Borda:** `2px`
- **Sombras:** elevada `0 2px 0 #E6E1D1, 0 20px 40px -18px rgb(var(--ds-text-rgb) / .28)`; sobreposição `0 30px 70px -20px rgb(var(--ds-text-rgb) / .32)`
- **Seção:** `128px` (no celular `72px`); largura máxima `1160px`; margem lateral `clamp(18px, 5vw, 64px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `200ms`, toque `100ms`, revelação `800ms`, entrada `1000ms`, escalonamento `80ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-sm)` | `14px 26px` | - |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-sm)` | `12px 24px` | `2px solid var(--ds-text)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `28px` | `1px solid #E6E1D1` |
| Campo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `13px 16px` | `2px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-text)` | `3px` | `4px 10px` | - |
| Navegação | `rgb(var(--ds-background-rgb) / .94)` | `var(--ds-text)` | - | `16px 0` | `1px solid var(--ds-line)` |

## Faça

- um marca-texto por bloco; setas que apontam para o CTA; pauta só em seções de leitura.
- fotografia presa com fita, borda branca de 6 px e leve rotação.

## Não faça

- parágrafos em letra manuscrita; Caveat abaixo de 28 px; mais de três rabiscos por tela.
- papel envelhecido, manchas de café, textura de papel amassado.
- marca-texto atrás de `text-muted` ou de links.

## Tom de voz

Professor que fala de igual para igual: direto, didático, com exemplos concretos. Pode usar "anota aí" e listas numeradas. Exemplos de CTA: "Quero minha vaga na turma", "Baixar o material de apoio", "Começar pela aula 1".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="caderno" data-mw-mode="light" data-mw-material="paper" data-mw-em="highlight">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Caveat:wght@500;700&family=Figtree:wght@400;600;700&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=caderno&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=caderno&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.
