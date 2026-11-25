# The Verge (`the-verge`)

> Tabloide de tecnologia no quase preto. Títulos condensados enormes, menta ácida e ultravioleta em blocos chapados e cartões de 20 px com fio branco.

**Estilo de marca.** Este sistema recria o visual da marca The Verge como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (The Verge) |
| Família | Neon |
| Tags | escuro, condensada, menta, ultravioleta, mono |
| Modos | padrão escuro; não tem modo alternativo |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Preciso |
| Destaque nos títulos | Marca-texto |
| Fontes | Anton (display; pesos 400); Space Grotesk (body; pesos 500, 700); Space Mono (label; pesos 700) |

## Caráter

The Verge. Tabloide de tecnologia no quase preto. Títulos condensados enormes, menta ácida e ultravioleta como fita de alerta, rótulos em mono caixa alta e cartões de 20 px com fio branco.

- **Palavras-chave:** alto, chapado, noturno
- **Parece com:** capa de site de tecnologia em dia de lançamento, flyer de festa colado num mural, console de desenvolvedor
- **Nunca parece com:** 

## Cores, modo escuro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#131313` | o canvas de toda a página. Quase preto, com calor suficiente para parecer negativo de jornal. |
| surface | `--ds-surface` | `#2D2D2D` | ardósia dos botões secundários e dos cartões que não viram bloco de cor. **surface-2 `#313131`**: o tom da moldura de imagem, usado como fundo alternado. |
| surface-2 | `--ds-surface-2` | `#313131` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#FFFFFF` | título e corpo em branco; linha fina, data e crédito no cinza médio (6,1:1 no canvas, 4,5:1 na ardósia). |
| text-muted | `--ds-text-muted` | `#949494` | título e corpo em branco; linha fina, data e crédito no cinza médio (6,1:1 no canvas, 4,5:1 na ardósia). |
| accent | `--ds-accent` | `#3CFFD0` | a menta é o botão principal, a faixa final, o sublinhado ativo e o rótulo de seção. Como texto (**accent-text**) ela passa folgada no escuro (14,5:1) e fica em rótulos e links; nunca em corpo de texto abaixo de 16 px. |
| on-accent | `--ds-on-accent` | `#000000` | a menta é o botão principal, a faixa final, o sublinhado ativo e o rótulo de seção. Como texto (**accent-text**) ela passa folgada no escuro (14,5:1) e fica em rótulos e links; nunca em corpo de texto abaixo de 16 px. |
| accent-text | `--ds-accent-text` | `#3CFFD0` | Links e destaque em texto. |
| focus | `--ds-focus` | `#1EAEDB` | o ciano reservado ao anel de foco. |
| line | `--ds-line` | `#313131` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#949494` | Bordas de campos e controles. |
| success | `--ds-success` | `#3CFFD0` | Sucesso. |
| danger | `--ds-danger` | `#6D28FF` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#3CFFD0` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#884FFF` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#FFE14D` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#FF5FA8` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#FF7A2F` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Anton | `clamp(3.25rem, 1.2rem + 6.4vw, 6.75rem)` | 400 | 0.92 | 0.01em | none |
| Título de seção (`headline`) | Space Grotesk | `clamp(1.75rem, 1.2rem + 1.8vw, 2.5rem)` | 700 | 1 | normal | none |
| Título (`title`) | Space Grotesk | `clamp(1.25rem, 1.1rem + 0.5vw, 1.5rem)` | 700 | 1.05 | normal | none |
| Corpo (`body`) | Space Grotesk | `clamp(1rem, 0.97rem + 0.15vw, 1.0625rem)` | 500 | 1.6 | normal | none |
| Corpo pequeno (`body-sm`) | Space Grotesk | `0.8125rem` | 500 | 1.6 | normal | none |
| Rótulo (`label`) | Space Mono | `0.75rem` | 700 | 1.3 | 0.125em | uppercase |
| Mono (`mono`) | Space Mono | `0.6875rem` | 700 | 1.2 | 0.1em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `2px`, md `20px`, lg `24px`, pílula `9999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 0 0 1px #C2C2C2`; sobreposição `0 0 0 1px rgb(var(--ds-on-accent-rgb) / .33)`
- **Seção:** `88px` (no celular `48px`); largura máxima `1300px`; margem lateral `clamp(20px, 3.4vw, 48px)`; vão entre cartões `20px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `150ms`, toque `100ms`, revelação `600ms`, entrada `900ms`, escalonamento `50ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-lg)` | `10px 24px` | - |
| Botão secundário | `var(--ds-surface)` | `#E9E9E9` | `var(--ds-radius-lg)` | `10px 24px` | `1px solid var(--ds-surface)` |
| Cartão | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-md)` | `24px` | `1px solid var(--ds-text)` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `10px 14px` | `1px solid var(--ds-line-strong)` |
| Selo | `#5200FF` | `var(--ds-text)` | `var(--ds-radius-md)` | `4px 10px` | - |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `10px 0` | `1px solid var(--ds-line)` |

## Faça

- canvas `#131313` em toda a página e cor só em blocos chapados ou fios de 1 px.
- display condensado só acima de 52 px; rótulos, datas e botões em mono caixa alta com tracking.
- alterne um bloco de cor entre cartões contornados para quebrar o ritmo.
- a página leva o nome e a marca do usuário, com o nome dele na navegação e no rodapé.

## Não faça

- fundo claro, sombra, gradiente, canto reto ou menta como lavagem de fundo.
- menta em texto corrido pequeno; ela fica em rótulo, link e preenchimento.

## Tom de voz

Tom de blog de tecnologia que comenta enquanto informa: frases curtas, de 8 a 16 palavras, com uma opinião clara por parágrafo e ironia leve. Títulos diretos, às vezes com dois-pontos. Rótulos e horários em caixa alta ("AGORA", "14:32", "ANÁLISE"). Números sempre em algarismo, com unidade colada ("120 Hz", "R$ 3.400", "48 h"). Exemplos de CTA: "COMEÇAR AGORA", "LER A ANÁLISE", "ENTRAR NA LISTA".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="the-verge" data-mw-mode="dark" data-mw-material="flat" data-mw-em="highlight">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Anton:wght@400&family=Space+Grotesk:wght@500;700&family=Space+Mono:wght@700&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=the-verge&mode=dark` (guia de estilo) e `design-systems/_specimen/index.html?ds=the-verge&mode=dark` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/theverge/DESIGN.md (licença MIT). Usado: papéis de cor (canvas, ardósia, menta, ultravioleta, cinzas, foco), hierarquia tipográfica, escala de raios, componentes, linha do tempo de cartões e regras de uso

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.
