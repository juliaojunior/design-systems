# Recreio (`recreio`)

> Cores primárias de parquinho e peças que parecem de plástico. Alegria grande, clara e segura para quem compra para os filhos.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Infantil |
| Tags | infantil, primárias, contorno, sombra-dura, claro |
| Modos | padrão claro; não tem modo alternativo |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Elástico |
| Destaque nos títulos | Marca-texto |
| Fontes | Baloo 2 (display; pesos 700, 800); Quicksand (body; pesos 500, 700) |

## Caráter

Recreio. Cores primárias de parquinho, letras gordas e peças que parecem de plástico de brinquedo. Para brinquedos, festas infantis, escolas, roupas e produtos para a família.

- **Palavras-chave:** brincalhão, robusto, primário, confiável
- **Parece com:** loja de brinquedos educativos, escola de educação infantil, marca de roupa infantil, buffet de festas
- **Nunca parece com:** neobrutalismo preto e branco, papelaria pastel, desenho animado com personagem licenciado

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FFF6DF` | areia de parquinho, um creme-manteiga que aquece as primárias. |
| surface | `--ds-surface` | `#FFFFFF` | as peças brancas. **surface-2 `#FFE7A3`**: faixa amarelo-sol clara para seções alternadas. |
| surface-2 | `--ds-surface-2` | `#FFE7A3` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#233D7B` | anil-marinho, no lugar do preto. Mede 9,6:1 na areia e é a cor de todo contorno e de toda sombra dura. |
| text-muted | `--ds-text-muted` | `#4A5A8A` | anil médio para apoio. |
| accent | `--ds-accent` | `#D22B3B` | vermelho-cereja, o botão principal. Rótulo branco a 5,1:1. Como texto, `accent-text #C02536`. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#C02536` | Links e destaque em texto. |
| focus | `--ds-focus` | `#1769C2` | azul de escorregador, 5:1 na areia. |
| line | `--ds-line` | `#F0DDA8` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#233D7B` | Bordas de campos e controles. |
| success | `--ds-success` | `#2E8B3A` | Sucesso. |
| danger | `--ds-danger` | `#B8262F` | Erro. |
| warning | `--ds-warning` | `#c47f08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#D22B3B` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#1F6FD1` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#B07D00` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#0F968A` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#7B4FD6` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Baloo 2 | `clamp(3rem, 1.6rem + 6vw, 7.25rem)` | 800 | 1 | -0.02em | none |
| Título de seção (`headline`) | Baloo 2 | `clamp(2.2rem, 1.4rem + 3vw, 3.9rem)` | 800 | 1.04 | -0.015em | none |
| Título (`title`) | Baloo 2 | `clamp(1.35rem, 1.15rem + 0.7vw, 1.8rem)` | 700 | 1.15 | normal | none |
| Corpo (`body`) | Quicksand | `clamp(1.0625rem, 1rem + 0.25vw, 1.1875rem)` | 500 | 1.6 | normal | none |
| Corpo pequeno (`body-sm`) | Quicksand | `0.96875rem` | 500 | 1.55 | normal | none |
| Rótulo (`label`) | Quicksand | `0.8125rem` | 700 | 1.25 | 0.1em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `12px`, md `20px`, lg `28px`, pílula `999px`
- **Borda:** `3px`
- **Sombras:** elevada `0 10px 0 var(--ds-text)`; sobreposição `0 12px 0 var(--ds-text), 0 36px 70px -24px rgb(var(--ds-text-rgb) / .4)`
- **Seção:** `112px` (no celular `68px`); largura máxima `1200px`; margem lateral `clamp(16px, 4.5vw, 56px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.22,1,.36,1)`; entrada e saída `cubic-bezier(.65,0,.35,1)`
- **Durações:** hover `160ms`, toque `100ms`, revelação `650ms`, entrada `900ms`, escalonamento `60ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-pill)` | `15px 30px` | `3px solid var(--ds-text)` |
| Botão secundário | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `15px 30px` | `3px solid var(--ds-text)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `28px` | `3px solid var(--ds-text)` |
| Campo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `14px 18px` | `3px solid var(--ds-text)` |
| Selo | `#FFC93C` | `var(--ds-text)` | `var(--ds-radius-pill)` | `4px 14px` | `2px solid var(--ds-text)` |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `14px 0` | `3px solid var(--ds-text)` |

## Faça

- contorno e sombra sempre no mesmo anil; alinhamento de grade firme; um vermelho por seção.
- fotografia de crianças e produtos em luz do dia, recortada sobre blocos de cor.

## Não faça

- sombra preta, sombra com desfoque em cartão, contorno fino de 1 px.
- personagens de desenho animado licenciados, texto sobre os blocos de piscina e grama em peso fino.
- mais de quatro cores de bloco por tela.

## Tom de voz

Fala com os pais: clara, alegre e segura, com informação prática (idade, material, segurança). Sem infantilizar. Exemplos de CTA: "Quero o kit da festa", "Ver brinquedos por idade", "Agendar uma visita".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="recreio" data-mw-mode="light" data-mw-material="flat" data-mw-em="highlight">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Baloo+2:wght@700;800&family=Quicksand:wght@500;700&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=recreio&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=recreio&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.
