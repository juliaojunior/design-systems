# Al Jazeera (`al-jazeera`)

> Redação de notícias em papel branco. Manchetes densas em Roboto negrito, laranja saturado só como marca de seção e pílulas pretas para a ação.

**Estilo de marca.** Este sistema recria o visual da marca Al Jazeera como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (Al Jazeera) |
| Família | Editorial |
| Tags | notícia, roboto, laranja, denso, claro |
| Modos | padrão claro; alternativo escuro |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Preciso |
| Destaque nos títulos | Sublinhado |
| Fontes | Roboto (body; pesos 400, 700) |

## Caráter

Al Jazeera. Redação de notícias em papel branco. Manchetes densas em Roboto negrito, um laranja saturado que só marca identidade (barras de seção e sublinhado), pílulas pretas para a ação e um vermelho reservado ao ao vivo; o modo escuro é a face institucional, em quase preto, índigo e âmbar.

- **Palavras-chave:** urgente, denso, sóbrio
- **Parece com:** primeira página de portal de notícias, cobertura ao vivo, página institucional de emissora
- **Nunca parece com:** 

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FFFFFF` | o papel. **surface `#F0F0F0`**: o cartão de newsletter e o divisor mais claro. **surface-2 `#D8D8D8`**: o tom do fio, como preenchimento de estado. |
| surface | `--ds-surface` | `#F0F0F0` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#D8D8D8` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#000000` | manchete, rótulo e texto. **text-muted `#595959`** (ardósia): data, crédito, rótulo de seção e o numeral grande do "mais lidas"; 7:1 no branco. |
| text-muted | `--ds-text-muted` | `#595959` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#000000` | a ação da marca é a pílula preta; **accent-text** é o mesmo preto, então links são pretos e sublinhados. **focus** também é preto (21:1). |
| on-accent | `--ds-on-accent` | `#FFFFFF` | a ação da marca é a pílula preta; **accent-text** é o mesmo preto, então links são pretos e sublinhados. **focus** também é preto (21:1). |
| accent-text | `--ds-accent-text` | `#000000` | Links e destaque em texto. |
| focus | `--ds-focus` | `#000000` | Anel de foco do teclado. |
| line | `--ds-line` | `#D8D8D8` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#595959` | Bordas de campos e controles. |
| success | `--ds-success` | `#2E7D32` | a referência não tem cor de sucesso (a notícia fica neutra); este verde existe só para formulário. |
| danger | `--ds-danger` | `#C31833` | Erro. |
| warning | `--ds-warning` | `#bf7c08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#CC7500` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#BC0000` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#595959` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#009A9A` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#272967` | Gráficos: série 5. |

## Cores, modo escuro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#181818` | Fundo da página. |
| surface | `--ds-surface` | `#272967` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#100E2F` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#FFFFFF` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#DDDDDD` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#FFA000` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#000000` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#FFA000` | Links e destaque em texto. |
| focus | `--ds-focus` | `#FFC500` | Anel de foco do teclado. |
| line | `--ds-line` | `#323232` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#BEBEBE` | Bordas de campos e controles. |
| success | `--ds-success` | `#4CAF50` | Sucesso. |
| danger | `--ds-danger` | `#D04D4D` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#FFA000` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#00CBCA` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#DDDDDD` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#D04D4D` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#FFC500` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Roboto | `clamp(2.5rem, 1.5rem + 3.4vw, 4.25rem)` | 700 | 1.12 | 0em | none |
| Título de seção (`headline`) | Roboto | `clamp(1.75rem, 1.3rem + 1.5vw, 2.5rem)` | 700 | 1.2 | 0em | none |
| Título (`title`) | Roboto | `clamp(1.125rem, 1rem + 0.5vw, 1.5rem)` | 700 | 1.3 | 0em | none |
| Corpo (`body`) | Roboto | `1rem` | 400 | 1.5 | 0em | none |
| Corpo pequeno (`body-sm`) | Roboto | `0.875rem` | 400 | 1.45 | 0em | none |
| Rótulo (`label`) | Roboto | `0.875rem` | 400 | 1.2 | 0.02em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `2px`, md `10px`, lg `18px`, pílula `9999px`
- **Borda:** `1px`
- **Sombras:** elevada `none`; sobreposição `0 6px 12px rgb(var(--ds-text-rgb) / .175)`
- **Seção:** `72px` (no celular `48px`); largura máxima `1100px`; margem lateral `clamp(15px, 3vw, 32px)`; vão entre cartões `16px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `150ms`, toque `100ms`, revelação `500ms`, entrada `800ms`, escalonamento `40ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-lg)` | `8px 18px` | - |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-lg)` | `8px 18px` | `1px solid var(--ds-line-strong)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `20px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-capsule)` | `10px 15px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-text)` | `var(--ds-background)` | `var(--ds-radius-pill)` | `3px 10px` | - |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `6px 0` | `1px solid var(--ds-line)` |

## Faça

- deixe o laranja só na barra de seção e no sublinhado; a ação é preta.
- abra cada seção editorial com a barra laranja e um rótulo em caixa alta.
- mantenha a grade densa, com fios e contraste de peso, sem sombra.
- a página leva o nome e a marca do usuário, com o nome dele na navegação e no rodapé.

## Não faça

- botão ou link laranja; vermelho decorativo; cantos arredondados em foto de matéria.
- misturar o dourado e o índigo da rede com o laranja da notícia na mesma tela.

## Tom de voz

Tom de agência de notícias: frases de 10 a 18 palavras, sujeito, verbo e fato, sem adjetivo de venda. Manchete com o dado mais forte no começo. Horário em 24 h ("14h32"), números em algarismo com unidade ("R$ 84 mil", "72%"), fonte citada. Rótulos de seção em caixa alta e uma ou duas palavras ("ANÁLISE", "MAIS LIDAS"). Exemplos de CTA: "Assinar a newsletter", "Ler a cobertura", "Cadastrar".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="al-jazeera" data-mw-mode="light" data-mw-material="flat" data-mw-em="underline">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Roboto:wght@400;700&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=al-jazeera&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=al-jazeera&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/aljazeera/DESIGN.md (licença MIT). Usado: papéis de cor das duas polaridades (notícia e rede), hierarquia tipográfica em Roboto, escala de raios, componentes, barra laranja de seção e regras de uso

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.
