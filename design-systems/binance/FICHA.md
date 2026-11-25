# Binance (`binance`)

> Quase preto com um amarelo de alta voltagem no botão, nos números grandes e na frase de destaque. Cartões grafite de cantos curtos e verde e vermelho de cotação.

**Estilo de marca.** Este sistema recria o visual da marca Binance como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (Binance) |
| Família | Produto escuro |
| Tags | amarelo, escuro, cripto, cotação, denso |
| Modos | padrão escuro; alternativo claro |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Preciso |
| Destaque nos títulos | Cor de destaque |
| Fontes | Sora (display; pesos 400, 600, 700); IBM Plex Sans (mono; pesos 500) |

## Caráter

Binance. O estilo visual da Binance. Fundo quase preto, um amarelo de alta voltagem em todo botão principal, em números grandes e na frase de destaque, cartões grafite de cantos curtos, títulos em negrito e verde e vermelho de cotação; as telas de compra vão para o claro, com o mesmo amarelo.

- **Palavras-chave:** enérgico, denso, confiável
- **Parece com:** corretora de cripto de grande volume, plataforma de negociação, painel de mercado
- **Nunca parece com:** banco institucional sereno, editorial de revista, app pastel

## Cores, modo escuro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#0B0E11` | quase preto com um fundo quente, nunca preto puro. **surface `#1E2329`**: cartões, tabelas de mercado, botões secundários. **surface-2 `#2B3139`**: cartões aninhados, selos, itens em hover. O fio no escuro é o mesmo `#2B3139`: a borda parece um degrau de superfície. |
| surface | `--ds-surface` | `#1E2329` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#2B3139` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#EAECEF` | o texto corrido do escuro, de propósito um pouco abaixo do branco (16,4:1). **text-muted `#929AA5`** (6,8:1); o cinza mais escuro da referência, `#707A8A`, mede 3,65:1 no cartão e fica só como fio forte. |
| text-muted | `--ds-text-muted` | `#929AA5` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#FCD535` | o amarelo, com texto `#181A20` a 12,2:1. No escuro ele também é texto (13,6:1): números de prova, frase de destaque, link. |
| on-accent | `--ds-on-accent` | `#181A20` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#FCD535` | Links e destaque em texto. |
| focus | `--ds-focus` | `#3B82F6` | o azul do anel de foco da marca. |
| line | `--ds-line` | `#2B3139` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#707A8A` | Bordas de campos e controles. |
| success | `--ds-success` | `#0ECB81` | Sucesso. |
| danger | `--ds-danger` | `#F6465D` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#FCD535` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#3B82F6` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#2DBDB6` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#0ECB81` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#F6465D` | Gráficos: série 5. |

## Cores, modo claro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FFFFFF` | Fundo da página. |
| surface | `--ds-surface` | `#FAFAFA` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#F5F5F5` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#181A20` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#6A7484` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#FCD535` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#181A20` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#9D6900` | Links e destaque em texto. |
| focus | `--ds-focus` | `#3B82F6` | Anel de foco do teclado. |
| line | `--ds-line` | `#EAECEF` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#707A8A` | Bordas de campos e controles. |
| success | `--ds-success` | `#00A55E` | Sucesso. |
| danger | `--ds-danger` | `#F6465D` | Erro. |
| warning | `--ds-warning` | `#c98208` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#B18B00` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#3B82F6` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#00A19B` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#00A55E` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#F6465D` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Sora | `clamp(2.5rem, 1.4rem + 3.4vw, 4rem)` | 700 | 1.1 | -0.016em | none |
| Título de seção (`headline`) | Sora | `clamp(1.875rem, 1.3rem + 1.8vw, 2.5rem)` | 600 | 1.15 | -0.008em | none |
| Título (`title`) | Sora | `clamp(1.125rem, 1rem + 0.5vw, 1.5rem)` | 600 | 1.3 | normal | none |
| Corpo (`body`) | Sora | `0.9375rem` | 400 | 1.5 | normal | none |
| Corpo pequeno (`body-sm`) | Sora | `0.8125rem` | 400 | 1.5 | normal | none |
| Rótulo (`label`) | Sora | `0.75rem` | 600 | 1.4 | normal | none |
| Mono (`mono`) | IBM Plex Sans | `1rem` | 500 | 1.4 | normal | none |

## Forma, espaço e movimento

- **Raios:** sm `6px`, md `8px`, lg `12px`, pílula `9999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 12px 32px -12px rgb(0 0 0 / .5)`; sobreposição `0 24px 64px -16px rgb(0 0 0 / .6)`
- **Seção:** `80px` (no celular `56px`); largura máxima `1280px`; margem lateral `clamp(16px, 4vw, 40px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.2,.8,.2,1)`; entrada e saída `cubic-bezier(.65,0,.35,1)`
- **Durações:** hover `150ms`, toque `100ms`, revelação `550ms`, entrada `850ms`, escalonamento `40ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-sm)` | `12px 24px` | - |
| Botão secundário | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `12px 24px` | `1px solid var(--ds-line)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-lg)` | `24px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `10px 16px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-md)` | `4px 10px` | - |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `12px 0` | `1px solid var(--ds-line)` |

## Faça

- o amarelo em todo botão principal, nos números de prova e na frase de destaque; sempre com texto preto.
- todo número em Plex tabular; variação de preço em verde ou vermelho só no texto, com seta.
- escuro para vitrine e mercado, claro para comprar, depositar e preencher.
- o rodapé claro fechando a página escura.

## Não faça

- uma segunda cor de marca, amarelo em texto corrido ou em fundo grande, texto branco no amarelo.
- verde e vermelho de cotação como sucesso e erro genéricos, ou como fundo de cartão.
- título em 400, gradiente atmosférico, vidro.

## Tom de voz

Frases curtas e afirmativas, com números no centro da prova. Títulos de três a seis palavras; frases de prova curtas podem ir em caixa alta, sempre com as palavras e os números do usuário. Números completos, com separador de milhar e unidade ("1.284.903 clientes", "R$ 42.940.118", "+0,45 %"). CTAs de duas palavras: "Cadastre-se", "Comprar agora", "Ver mercados".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="binance" data-mw-mode="dark" data-mw-material="flat" data-mw-em="accent">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Sora:wght@400;600;700&family=IBM+Plex+Sans:wght@500&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=binance&mode=dark` (guia de estilo) e `design-systems/_specimen/index.html?ds=binance&mode=dark` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/binance/DESIGN.md (licença MIT). Usado: paleta dos dois modos (quase preto, grafites, amarelo e seus estados, tinta, cinzas, fios, verde e vermelho de cotação, turquesa, azul de foco), hierarquia tipográfica (títulos 600 e 700, corpo de 14 px, números na família tabular), raios curtos, espaçamento denso e descrição dos componentes

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.
