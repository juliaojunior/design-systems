# Atelier (`atelier`)

> Catálogo de museu montado na bancada do ateliê; kraft, recortes sobrepostos e uma faísca de coral.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Editorial |
| Tags | serifa-itálica, colagem, kraft, quente, claro |
| Modos | padrão claro; não tem modo alternativo |
| Material | Papel: cartões como folhas: textura discreta, sombra curta, borda fina |
| Movimento | Calmo |
| Destaque nos títulos | Marca-texto |
| Fontes | Playfair Display (display; pesos 400; itálico); DM Sans (body; pesos 400, 600); DM Mono (mono; pesos 500) |

## Caráter

Atelier. Catálogo de museu montado na bancada do ateliê. Papel kraft, recortes sobrepostos, uma itálica de alto contraste nos títulos e um coral que acende a ação; para cursos criativos, estúdios, marcas autorais e exposições.

- **Palavras-chave:** autoral, tátil, curado
- **Parece com:** catálogo de exposição, caderno de processo de um estúdio, livro de artista
- **Nunca parece com:** painel corporativo, landing de tecnologia, tela lisa sem matéria. Também não é o Papel & Tinta: o fundo é kraft (mais escuro que a página), os títulos são itálicos inteiros e o coral recebe rótulo em tinta, não em creme

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#ECE4D3` | kraft claro, o tampo da mesa. É mais escuro que as peças, que parecem coladas por cima. |
| surface | `--ds-surface` | `#F6F1E6` | o recorte de papel claro onde ficam cartões, citações e formulários. **surface-2 `#E2D8C3`**: kraft dobrado, para rodapé e áreas de apoio. |
| surface-2 | `--ds-surface-2` | `#E2D8C3` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#1B1A17` | tinta, 13,8:1 no kraft e 15,5:1 no recorte. |
| text-muted | `--ds-text-muted` | `#57514A` | legenda de obra, ficha técnica, metadado. 6,2:1. |
| accent | `--ds-accent` | `#EC6B4E` | coral. Fundo do botão e das tiras de destaque, sempre com rótulo em tinta `#1B1A17` (5,6:1); nunca rótulo branco, que não passa. |
| on-accent | `--ds-on-accent` | `#1B1A17` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#A83A24` | o coral queimado que vira texto e link (5,0:1 no kraft, 5,7:1 no recorte). |
| focus | `--ds-focus` | `#2D4E9C` | azul-ultramar, o único azul do sistema, 6,2:1. |
| line | `--ds-line` | `#D3C8B2` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#7D7364` | Bordas de campos e controles. |
| success | `--ds-success` | `#5A6B22` | Sucesso. |
| danger | `--ds-danger` | `#B3301E` | Erro. |
| warning | `--ds-warning` | `#b57508` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#C24E37` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#946E0C` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#5F6F2A` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#3456A8` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#8A4A78` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Playfair Display | `clamp(3rem, 1.3rem + 6.6vw, 7.25rem)` | 400 | 0.98 | -0.02em | none |
| Título de seção (`headline`) | Playfair Display | `clamp(2rem, 1.3rem + 2.8vw, 3.75rem)` | 400 | 1.05 | -0.015em | none |
| Título (`title`) | DM Sans | `clamp(1.125rem, 1.04rem + 0.4vw, 1.375rem)` | 600 | 1.3 | -0.01em | none |
| Corpo (`body`) | DM Sans | `clamp(1rem, 0.96rem + 0.2vw, 1.125rem)` | 400 | 1.62 | normal | none |
| Corpo pequeno (`body-sm`) | DM Sans | `0.875rem` | 400 | 1.5 | normal | none |
| Rótulo (`label`) | DM Mono | `0.75rem` | 500 | 1.35 | 0.06em | uppercase |
| Mono (`mono`) | DM Mono | `0.8125rem` | 500 | 1.5 | normal | none |

## Forma, espaço e movimento

- **Raios:** sm `2px`, md `4px`, lg `6px`, pílula `999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 2px 0 rgb(var(--ds-text-rgb) / .05), 0 22px 40px -18px rgb(74 52 22 / .34)`; sobreposição `0 34px 80px -24px rgb(40 28 12 / .40)`
- **Seção:** `128px` (no celular `72px`); largura máxima `1240px`; margem lateral `clamp(18px, 5vw, 64px)`; vão entre cartões `32px`
- **Curvas:** saída `cubic-bezier(.22,1,.36,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `240ms`, toque `100ms`, revelação `850ms`, entrada `1100ms`, escalonamento `80ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-sm)` | `15px 26px` | - |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-sm)` | `14px 25px` | `1px solid var(--ds-text)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `28px` | `none` |
| Campo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `13px 15px` | `1px solid var(--ds-line-strong)` |
| Selo | `#E8D49C` | `var(--ds-text)` | `var(--ds-radius-sm)` | `4px 10px` | - |
| Navegação | `rgb(var(--ds-background-rgb) / .94)` | `var(--ds-text)` | - | `18px 0` | `1px solid var(--ds-line)` |

## Faça

- sobreponha peças, gire pouco, deixe a fita aparecer.
- use o coral como faísca: botão, uma tira, um círculo.
- numere as peças como num catálogo.

## Não faça

- girar mais de 1,5°, girar parágrafos longos, pôr fita sobre texto.
- rótulo branco no coral (não passa de 3:1), gradiente, vidro, neon.
- títulos em caixa alta; a itálica perde a graça.

## Tom de voz

Tom de curadoria: frases curtas, concretas, que nomeiam o material e o processo. Primeira pessoa do plural. CTAs: "Quero minha vaga no ateliê", "Ver o catálogo completo", "Agendar uma visita".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="atelier" data-mw-mode="light" data-mw-material="paper" data-mw-em="highlight">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;1,400&family=DM+Sans:wght@400;600&family=DM+Mono:wght@500&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=atelier&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=atelier&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.
