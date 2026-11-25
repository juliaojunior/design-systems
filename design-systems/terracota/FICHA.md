# Terracota (`terracota`)

> Argila cozida, parede caiada e pincel à mão. O calor de um ateliê de cerâmica à beira-mar.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Orgânico |
| Tags | argila, quente, artesanal, claro, mediterrâneo |
| Modos | padrão claro; não tem modo alternativo |
| Material | Papel: cartões como folhas: textura discreta, sombra curta, borda fina |
| Movimento | Calmo |
| Destaque nos títulos | Sublinhado |
| Fontes | Gloock (display; pesos 400); Karla (body; pesos 400, 700; itálico) |

## Caráter

Terracota. Argila cozida ao sol, cal e ofício mediterrâneo. Calor artesanal para cerâmica, gastronomia, pousadas, arquitetura de terra e marcas feitas à mão.

- **Palavras-chave:** tátil, solar, feito à mão
- **Parece com:** catálogo de olaria, cardápio de restaurante de azeite e forno a lenha, pousada de pedra
- **Nunca parece com:** fast food, construtora genérica, marca de tinta industrial

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#F5ECE0` | parede caiada com a luz da tarde. |
| surface | `--ds-surface` | `#FBF5EC` | cal nova, para cartões. **surface-2 `#EEDFCC`**: argila crua, para badges, tabelas e faixas. |
| surface-2 | `--ds-surface-2` | `#EEDFCC` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#36241B` | terra queimada, 12,6:1. |
| text-muted | `--ds-text-muted` | `#6A5143` | 6,3:1 no fundo. |
| accent | `--ds-accent` | `#B4462B` | terracota cozida, a cor da ação e da faixa pintada. Rótulo em cal `#FFF9F1` (5,2:1). Como texto, `accent-text #A3401F` (5,4:1). |
| on-accent | `--ds-on-accent` | `#FFF9F1` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#A3401F` | Links e destaque em texto. |
| focus | `--ds-focus` | `#2F6F8F` | azul de louça pintada, 4,7:1. O mesmo azul é o data-4, o par complementar da terracota. |
| line | `--ds-line` | `#E3D2BD` | juntas de reboco. **line-strong `#8E725D`**: borda de campos e do botão secundário, 3,8:1. |
| line-strong | `--ds-line-strong` | `#8E725D` | Bordas de campos e controles. |
| success | `--ds-success` | `#5E7A3A` | Sucesso. |
| danger | `--ds-danger` | `#9E2B22` | Erro. |
| warning | `--ds-warning` | `#bc7a08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#B4462B` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#A0701A` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#6E7B3F` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#2F6F8F` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#7A4D6A` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Gloock | `clamp(2.9rem, 1.4rem + 5.6vw, 6.5rem)` | 400 | 0.98 | -0.02em | none |
| Título de seção (`headline`) | Gloock | `clamp(2rem, 1.35rem + 2.6vw, 3.5rem)` | 400 | 1.05 | -0.01em | none |
| Título (`title`) | Gloock | `clamp(1.3rem, 1.12rem + 0.7vw, 1.7rem)` | 400 | 1.2 | 0em | none |
| Corpo (`body`) | Karla | `clamp(1rem, 0.96rem + 0.2vw, 1.125rem)` | 400 | 1.65 | normal | none |
| Corpo pequeno (`body-sm`) | Karla | `0.9375rem` | 400 | 1.55 | normal | none |
| Rótulo (`label`) | Karla | `0.75rem` | 700 | 1.3 | 0.16em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `4px`, md `10px`, lg `22px`, pílula `999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 2px 0 var(--ds-line), 0 20px 44px -22px rgb(var(--ds-text-rgb) / .22)`; sobreposição `0 32px 80px -24px rgb(var(--ds-text-rgb) / .3)`
- **Seção:** `128px` (no celular `72px`); largura máxima `1200px`; margem lateral `clamp(18px, 5vw, 56px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `220ms`, toque `100ms`, revelação `850ms`, entrada `1100ms`, escalonamento `70ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-md)` | `15px 26px` | - |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-md)` | `14px 25px` | `1.5px solid var(--ds-line-strong)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `32px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `14px 16px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `4px 12px` | - |
| Navegação | `rgb(var(--ds-background-rgb) / .92)` | `var(--ds-text)` | - | `18px 0` | `1px solid var(--ds-line)` |

## Faça

- fotos de material real (barro, madeira, linho, azeite, pão) com sombra de sol.
- uma faixa ondulada por seção, no máximo.

## Não faça

- laranja vivo, gradiente, vidro, neon, ícone 3D brilhante.
- botão em pílula ou de canto vivo.
- texto sobre foto sem scrim medido.

## Tom de voz

Calorosa e concreta, fala de material, tempo e mão. CTAs: "Encomendar a minha peça", "Ver a fornada da semana", "Reservar uma mesa".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="terracota" data-mw-mode="light" data-mw-material="paper" data-mw-em="underline">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Gloock:wght@400&family=Karla:ital,wght@0,400;0,700;1,400&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=terracota&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=terracota&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.
