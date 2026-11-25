# Stripe (`stripe`)

> Branco e azul-marinho, índigo elétrico só no botão e a malha de gradiente creme, lavanda e rubi no alto do hero. Títulos finos, de peso 300.

**Estilo de marca.** Este sistema recria o visual da marca Stripe como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (Stripe) |
| Família | Finanças |
| Tags | gradiente, índigo, claro, infraestrutura, pagamentos |
| Modos | padrão claro; alternativo escuro |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Calmo |
| Destaque nos títulos | Cor de destaque |
| Fontes | Mona Sans (display; pesos 300, 400) |

## Caráter

Stripe. O estilo visual da Stripe. Fundo branco, tinta azul-marinho, um índigo elétrico só na ação e a malha de gradiente em creme, laranja, lavanda, índigo e rubi no terço de cima da página, com títulos finos de peso 300.

- **Palavras-chave:** preciso, luminoso, transacional
- **Parece com:** infraestrutura financeira, plataforma para desenvolvedores, produto que mostra o próprio painel
- **Nunca parece com:** banco tradicional de mármore, página escura de cassino, cartaz com título pesado

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FFFFFF` | o branco da página e o branco frio das faixas de recurso abaixo do hero. |
| surface | `--ds-surface` | `#F6F9FC` | o branco da página e o branco frio das faixas de recurso abaixo do hero. |
| surface-2 | `--ds-surface-2` | `#F5E9D4` | o creme quente, a pausa entre faixas azuis e brancas. |
| text | `--ds-text` | `#0D253D` | azul-marinho, 15,6:1 no branco. É também o preenchimento dos painéis escuros e do plano em destaque. |
| text-muted | `--ds-text-muted` | `#61718A` | legendas, rótulos de tabela e rodapé. Usei o segundo cinza da referência porque o primeiro (`#64748D`) mede 4,49:1 no `#F6F9FC` e não passa. |
| accent | `--ds-accent` | `#533AFD` | o índigo. Só no botão cheio (um por faixa), no link e na palavra em destaque. Rótulo branco a 6,2:1; como texto, a mesma cor a 6,2:1 no branco. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#533AFD` | Links e destaque em texto. |
| focus | `--ds-focus` | `#533AFD` | Anel de foco do teclado. |
| line | `--ds-line` | `#E3E8EE` | fio de 1 px de cartões e tabelas. |
| line-strong | `--ds-line-strong` | `#7D97B1` | borda de campo. O fio de campo da referência, `#A8C3DE`, mede 1,8:1 no branco; escureci no mesmo matiz até 3:1. |
| success | `--ds-success` | `#108C3D` | a referência não documenta semânticas no marketing; o verde é deste sistema e o erro usa o rubi. |
| danger | `--ds-danger` | `#EA2261` | a referência não documenta semânticas no marketing; o verde é deste sistema e o erro usa o rubi. |
| warning | `--ds-warning` | `#c68108` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#533AFD` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#EA2261` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#9B6829` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#E356D9` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#1C1E54` | Gráficos: série 5. |

## Cores, modo escuro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#0D253D` | Fundo da página. |
| surface | `--ds-surface` | `#1C1E54` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#273951` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#FFFFFF` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#A8C3DE` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#533AFD` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#B9B9F9` | Links e destaque em texto. |
| focus | `--ds-focus` | `#B9B9F9` | Anel de foco do teclado. |
| line | `--ds-line` | `#273951` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#64748D` | Bordas de campos e controles. |
| success | `--ds-success` | `#108C3D` | Sucesso. |
| danger | `--ds-danger` | `#EA2261` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#665EFD` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#EA2261` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#9B6829` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#F96BEE` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#A8C3DE` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Mona Sans | `clamp(2.375rem, 1.5rem + 2.8vw, 3.5rem)` | 300 | 1.03 | -0.025em | none |
| Título de seção (`headline`) | Mona Sans | `clamp(1.875rem, 1.3rem + 1.9vw, 3rem)` | 300 | 1.15 | -0.02em | none |
| Título (`title`) | Mona Sans | `clamp(1.25rem, 1.1rem + 0.5vw, 1.625rem)` | 300 | 1.12 | -0.01em | none |
| Corpo (`body`) | Mona Sans | `1rem` | 300 | 1.4 | normal | none |
| Corpo pequeno (`body-sm`) | Mona Sans | `0.9375rem` | 300 | 1.4 | normal | none |
| Rótulo (`label`) | Mona Sans | `0.75rem` | 400 | 1.15 | 0.04em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `6px`, md `12px`, lg `16px`, pílula `9999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 8px 24px rgb(0 55 112 / .08), 0 2px 6px rgb(0 55 112 / .04)`; sobreposição `0 30px 60px -12px rgb(0 55 112 / .25), 0 18px 36px -18px rgb(0 0 0 / .3)`
- **Seção:** `96px` (no celular `64px`); largura máxima `1200px`; margem lateral `clamp(16px, 4vw, 32px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.65,0,.35,1)`
- **Durações:** hover `200ms`, toque `100ms`, revelação `800ms`, entrada `1100ms`, escalonamento `60ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-pill)` | `8px 16px` | - |
| Botão secundário | `var(--ds-background)` | `var(--ds-accent-text)` | `var(--ds-radius-pill)` | `8px 16px` | `1px solid var(--ds-accent-text)` |
| Cartão | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-md)` | `32px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `8px 12px` | `1px solid var(--ds-line-strong)` |
| Selo | `#B9B9F9` | `#412ECF` | `var(--ds-radius-pill)` | `4px 10px` | - |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `16px 0` | `1px solid var(--ds-line)` |

## Faça

- a malha em todo hero de marketing; um hero só de branco parece fora da marca.
- um botão índigo cheio por faixa; o resto é secundário ou link.
- títulos sempre em 300 com tracking negativo; números com algarismos tabulares.
- mostre o produto do usuário em painéis montados (tabela, gráfico, código), não em fotos genéricas.

## Não faça

- outras cores além das paradas da malha (creme, laranja, lavanda, índigo, rubi, magenta).
- índigo em texto corrido, nem título em 500 ou mais.
- botão retangular ou com padding menor que 8 × 16 px.

## Tom de voz

Frases curtas e afirmativas, registro técnico sem jargão, segunda pessoa ("você"). Números exatos, com algarismos e unidade ("R$ 84.210", "3,2 segundos", "12 países"), nunca arredondados para impressionar. Títulos de uma ideia só, CTAs de duas ou três palavras: "Começar agora", "Falar com vendas", "Ver a documentação". Sem exclamação.

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="stripe" data-mw-mode="light" data-mw-material="flat" data-mw-em="accent">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Mona+Sans:wght@300;400&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=stripe&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=stripe&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/stripe/DESIGN.md (licença MIT). Usado: paleta (índigo, marinho, creme, rubi, magenta, ocre, fios), hierarquia tipográfica (peso 300, tracking negativo, entrelinhas), raios, espaçamento, sombras e descrição dos componentes e da malha de gradiente

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.
