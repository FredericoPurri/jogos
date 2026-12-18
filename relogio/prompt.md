# Quantum Clock — especificação expandida

Relógio analógico flutuante de hiper-partículas, num único `.html` autocontido (HTML + CSS + JavaScript vanilla, sem biblioteca e sem rede). Tem que abrir em `file://`.

Esta versão guarda o pedido original e fecha o que fez a comparação anterior falhar:

- O relógio Grok desenhou os 12 números como **uma bolinha cada**. Não vale.
- O relógio Gemini **nasceu antes do canvas ter tamanho**. As partículas foram para o canto e o mostrador sumiu.
- O relógio GPT acertou o gênero (números de verdade, aro, ponteiros com brilho). O novo tem que ser mais legível, mais estável e mais fiel à física pedida, sem perder a cara de relógio.

Arquivo desta revanche: `relogio/index-grok.html`. Não altere os outros HTML da pasta.

Comentários do JavaScript em português. Código modular. Nada de `document.write`, nada de CDN, nada de fonte externa.

---

## 1. Página

- `html` e `body`: `overflow: hidden`, altura mínima da tela, margem zero.
- Fundo da página: gradiente radial, `#070b14` no centro e `#010204` nas bordas.
- Coluna centralizada: título, canvas, painel. Nada de barra de rolagem em desktop nem em 390×844.
- Título: `Quantum Clock`. Fonte do sistema, sem serifa, `letter-spacing` largo, gradiente neon suave (ciano → violeta). Abaixo, um subtítulo curto: `Hiper-partículas`.
- O canvas fica num container quadrado: `width: min(92vw, 550px)`, `aspect-ratio: 1 / 1`, `max-width: 550px`. Mobile-first.
- Painel flutuante, translúcido, `backdrop-filter: blur(16px)`, compacto, embaixo do canvas. Controles:
  1. Interruptor **Pulsação** (ligado por padrão).
  2. Select **Tema** com três opções: Neon Glow, Cyberpunk, Minimal Stark.
  3. Relógio digital `HH:MM:SS` em `font-variant-numeric: tabular-nums`, atualizado com **o mesmo** `Date` que move os ponteiros. Serve para conferir se o analógico não mente.
- Rótulos de verdade (`label`), não só texto solto. O painel não cobre o canvas.
- `prefers-reduced-motion: reduce`: pulsação começa desligada e a força do ponteiro fica desligada. A hora continua certa.

## 2. Canvas e desempenho

- Redesenhe no `resize` e no primeiro frame em que o container tiver `clientWidth >= 280`. Se a largura vier 0, **não** crie partícula: espere o próximo frame.
- High-DPI: `devicePixelRatio` limitado a **2**. `canvas.width/height` = tamanho CSS × dpr. `setTransform(dpr, 0, 0, dpr, 0, 0)`. Desenhe em pixel CSS, não em pixel físico.
- O sistema de coordenadas do mouse usa o retângulo do canvas: `(clientX - rect.left) * (larguraLógica / rect.width)`. Nunca use `innerWidth` como tamanho do bitmap.
- `requestAnimationFrame`. Aba oculta (`document.hidden`) cancela o loop e retoma ao voltar. Não deixe dois loops vivos.
- **Proibido alocar no frame:** sem `new Particle`, sem `push` em pool, sem criar array, sem `forEach` que gere closure nova em massa. Pools nascem no `resize` válido e são reaproveitados.
- Teto: mais de **1400** partículas vivas ao mesmo tempo (fundo + aro + traços + números + ponteiros), estável a 60 FPS em desktop.
- Estrelas desenham com `fillRect`. `shadowBlur` **não** entra nelas.

## 3. Poeira estelar

- Pool fixa de **800** estrelas, espalhadas por todo o canvas no `resize` (não no canto 0,0).
- Flutuam para cima com velocidade vertical suave e aleatória. Ao sair do topo, renascem na base, com x novo.
- Com o ponteiro ativo, estrela dentro de ~100 px é empurrada para longe (vento) e ganha brilho que decai sozinho (~0,9 por frame).
- Estrela **não** usa a mola do relógio. Ela não pode ser sugada para o centro nem para o canto.

## 4. Geometria do relógio

Centro no meio do canvas. Raio do aro ≈ 38% do lado. Todas as peças do relógio **já nascem no alvo** (`x = alvo`, `vx = 0`). Proibido nascer em `(0,0)`.

### 4.1 Aro

240 partículas em círculo uniforme. Com pulsação ligada, o raio oscila em onda senoidal pequena (cerca de ±2,5%) a partir de `performance.now()`, não só dos milissegundos do relógio (senão a pulsação treme a cada segundo). Com pulsação desligada, raio fixo.

### 4.2 Traços de minuto

60 traços entre o aro e os números. A cada 5 minutos o traço é um pouco mais longo. Não substituem os números.

### 4.3 Números de verdade

Os 12 números são **silhuetas de partículas**, em pé (o glifo não gira com o ângulo da hora). Só a âncora gira no círculo, por volta de `0,73 × raio`, para não colidir com o aro nem com o centro.

Glifo obrigatório, 5 colunas por 7 linhas, `#` acende partícula, `.` apaga. Uma partícula por `#`. Não engrosse, não troque o desenho.

```
0  .###.   1  ..#..   2  .###.   3  .###.   4  #...#
   #...#      .##..      #...#      #...#      #...#
   #...#      ..#..      ....#      ....#      #...#
   #...#      ..#..      ..##.      ..##.      #####
   #...#      ..#..      .#...      ....#      ....#
   #...#      ..#..      #....      #...#      ....#
   .###.      .###.      #####      .###.      ....#

5  #####   6  .###.   7  #####   8  .###.   9  .###.
   #....      #....      ....#      #...#      #...#
   #....      #....      ...#.      #...#      #...#
   ####.      ####.      ..#..      .###.      .####
   ....#      #...#      .#...      #...#      ....#
   #...#      #...#      .#...      #...#      #...#
   .###.      .###.      .#...      .###.      .###.
```

- 1 a 9: um glifo.
- 10, 11 e 12: dois glifos lado a lado (`1`+`0`, `1`+`1`, `1`+`2`), com um vão de uma coluna, escala ≈ 78% do glifo simples, para caber dentro do aro.
- Cada número de 1 a 9 tem **pelo menos 8** partículas. 10, 11 e 12 têm **pelo menos 16**.
- Guarde os 12 grupos separados (índice 0 = número 1 … índice 11 = número 12) para a validação poder contar.
- Tamanho da célula: entre 3,2 px e 6,5 px, proporcional ao raio. Os números não podem sair do canvas.

### 4.4 Ponteiros

Três pools fixas. Tamanho da partícula **diminui da base para a ponta**.

| Ponteiro | Partículas | Comprimento | Cor no tema Neon |
|---|---|---|---|
| Horas | 26 | 0,50 × raio | roxo `#c4b5fd`, mais espesso |
| Minutos | 42 | 0,74 × raio | ciano `#67e8f9` |
| Segundos | 58 | 0,90 × raio | rosa `#f472b6`, o mais fino |

Hora contínua, relógio local do sistema:

```
seg = segundos + milissegundos / 1000
min = minutos + seg / 60
hora = (horas % 12) + min / 60
ângulo = (valor / voltas) * 2π - π/2
```

12 aponta para cima, 3 para a direita, 6 para baixo, 9 para a esquerda. O digital do painel usa esses mesmos `horas/minutos/segundos` civis (24 h no digital, 12 h no ponteiro de horas).

Ordem de desenho: horas, minutos, segundos. Cápsula no centro, pequena, por cima da base.

### 4.5 Mola

Cada partícula do relógio (aro, traço, número, ponteiro, cápsula se for partícula) tem `vx`, `vy` e alvo.

Por frame, nesta ordem:

1. Força do ponteiro, só se `pointer.active === true` **e** o movimento reduzido estiver desligado.
2. Mola: `vx += (alvoX - x) * 0.07` e o mesmo em Y. A constante **0,07** é obrigatória.
3. Amortecimento: `vx *= 0.80` e o mesmo em Y. A constante **0,80** é obrigatória.
4. Integrar.

Anti-jitter, só com o ponteiro **inativo**: se a velocidade for menor que 0,04 px e a distância ao alvo for menor que 0,25 px, grude no alvo e zere a velocidade. Se a distância ao alvo passar de `1,8 × raio`, teletransporte de volta ao alvo. Isso impede o mostrador de morar no canto.

O ponteiro começa **inativo**. Não existe força em `(0,0)` no load. `mouseleave`, `pointerup` e `touchend` desligam.

## 5. Campo do mouse e do toque

Listeners no canvas (não na janela inteira), mouse e toque no mesmo cálculo. `touch-action: none` e `preventDefault` no `touchmove` para a página não rolar.

Raio de influência ≈ 150 px. Dentro dele, duas forças ao mesmo tempo:

1. **Radial:** repele, ao longo de `(dx, dy)` a partir do cursor.
2. **Orbital:** acelera na perpendicular `(-dy, dx)`. Tem que existir um produto com `-dy` e com `dx` (ou o espelho `(dy, -dx)`). Só empurrar para longe **não** cumpre o orbital.

As duas caem com a distância. Perto do cursor o efeito é visível; encostado no centro do relógio o aro não pode desmontar de vez (o teto da força e o snap da seção 4.5 seguram).

## 6. Desenho

- Rastro: no começo do frame, `fillRect` com `rgba(2, 3, 6, 0.18)` cobrindo o canvas lógico. Proibido limpar com alfa 1. Proibido `clearRect` sozinho.
- `shadowBlur` e `shadowColor` só no bloco dos ponteiros e da cápsula. Zere `shadowBlur` antes das estrelas, do aro, dos traços e dos números.
- Três temas, trocáveis ao vivo, sem reconstruir o mundo:

| | Neon Glow | Cyberpunk | Minimal Stark |
|---|---|---|---|
| Estrela / aro | ciano `#67e8f9` | amarelo `#fde047` | cinza `#e2e8f0` |
| Horas | `#c4b5fd` | `#f472b6` | `#94a3b8` |
| Minutos | `#67e8f9` | `#fde047` | `#e2e8f0` |
| Segundos | `#f472b6` | `#22d3ee` | `#f8fafc` |
| Brilho | `#67e8f9` | `#f472b6` | `#e2e8f0` (blur menor, ~8) |

Neon é o padrão. Minimal Stark não é “tudo apagado”: o segundo continua visível.

## 7. O que reprova na hora

- Número feito de uma partícula só, ou 12 pontos no lugar dos glifos.
- 10, 11 ou 12 desenhados como um único símbolo inventado, ou girados de lado.
- Partícula do relógio criada em `(0,0)` ou enquanto a largura do canvas é 0.
- `pointer.active` verdadeiro antes do primeiro movimento real.
- Força orbital ausente.
- `shadowBlur` ligado o frame inteiro.
- Limpar o canvas com retângulo opaco.
- `new` ou `push` de partícula dentro do loop de animação.
- Ponteiro que não acompanha o digital (12 h no ponteiro de horas, 24 h no painel).
- Dependência de rede, segundo arquivo, ou editar `index-gemini.html`, `index-gpt.html`, `index-claude.html`, `index.html`, `prompt.md` ou `validacao.md`.

## 8. Ordem honesta de grandeza

Depois do `resize` válido, os totais devem ficar nesta faixa:

- 800 estrelas
- 240 no aro
- 60 traços
- números: soma dos `#` dos glifos usados (1–9 uma vez; 1, 0, 1, 1, 1 e 2 nos duplos)
- 26 + 42 + 58 nos ponteiros

A soma tem que passar de 1400. Não invente partícula invisível só para encher a conta.
