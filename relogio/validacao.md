# Validação do Quantum Clock

Quem valida é o orquestrador, não o autor do `index-grok.html`. O autor não edita este arquivo nem o `prompt.md`.

Arquivo julgado: `relogio/index-grok.html`. Os outros relógios da pasta são testemunhas, não se mexe neles.

Máximo de **8** iterações de desenvolvimento. A iteração 1 é a primeira versão. Cada volta seguinte só existe se a anterior deixou gate aberto ou defeito visível.

## Como a prova roda

1. Ler o HTML e conferir os gates de código.
2. `new Function` no `<script>` inline. Erro de sintaxe reprova.
3. Abrir no Chrome headless (`virtual-time-budget` ≈ 1,8 s) e **olhar o screenshot**. Números ilegíveis ou partículas no canto reprovam, mesmo que o código “tenha” os glifos.
4. Comparar o ainda com `index-gpt.html` (o melhor da rodada antiga) e com `index-gemini.html` (o que estoura).

Não há nota parcial que salve um gate. Excelência só conta com todos os gates fechados.

## Gates

| ID | Tem que ser verdade |
|---|---|
| G1 | Um HTML só, sem `src` de script, sem URL `http`, abre em `file://`. |
| G2 | Script passa em `new Function`. |
| G3 | Título Quantum Clock, painel com pulsação, três temas e digital `HH:MM:SS`. |
| G4 | Canvas quadrado, no máximo 550 px, fundo radial escuro, sem rolagem. |
| G5 | HiDPI com dpr ≤ 2 e `setTransform`. Bitmap segue o container, não a janela. |
| G6 | Nada de partícula se a largura ainda é 0. Pools nascem no alvo, não em `(0,0)`. |
| G7 | Ponteiro começa inativo. Força só depois de movimento real. |
| G8 | 800 estrelas, 240 no aro, 60 traços. Estrela não usa a mola do relógio. |
| G9 | Glifos 5×7 iguais aos do prompt. 1–9 com ≥ 8 partículas. 10, 11 e 12 são dois glifos, em pé, com ≥ 16 partículas cada. |
| G10 | Mola `* 0.07` e amortecimento `* 0.80`, nesta física. |
| G11 | Força radial **e** orbital perpendicular (`-dy` com `dx`, ou o espelho). |
| G12 | Horas / minutos / segundos contínuos, com milissegundos. 12 em cima, 3 à direita. Digital usa o mesmo instante, em 24 h. |
| G13 | Ponteiros 26 / 42 / 58, tamanho diminuindo da base à ponta. Horas mais curto e grosso, segundos mais longo e fino. |
| G14 | Limpeza do frame com alfa perto de 0,18 (`rgba(2, 3, 6, 0.18)`). Sem `clearRect` no lugar do rastro. |
| G15 | `shadowBlur` só nos ponteiros e na cápsula, zerado antes do resto. |
| G16 | Três temas com as cores do prompt. Trocar tema não reconstrói o mundo. |
| G17 | Sem `new` de partícula e sem `push` de pool dentro de `requestAnimationFrame`. |
| G18 | Toque com `touch-action: none`. Aba oculta pausa o loop. `prefers-reduced-motion` corta pulsação e ímã. |
| G19 | Soma de partículas > 1400, contadas de verdade (estrela + aro + traço + número + ponteiro). |
| G20 | No screenshot, dá para ler 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11 e 12. O mostrador está no centro. As estrelas cobrem o céu, não um canto. Os três ponteiros se distinguem. |

## Excelência

Só depois dos gates. Não salvam reprovação.

| ID | Melhor que o GPT antigo |
|---|---|
| E1 | Glifos mais limpos que o traço grosso do GPT. O 8 não pode parecer duas barras. |
| E2 | Horas, minutos e segundos com comprimento e cor impossíveis de confundir. |
| E3 | Estrelas reagem ao ponteiro sem desmontar o relógio (o fracasso do Gemini). |
| E4 | Pulsação suave no aro, sem pular a cada virada de segundo. |
| E5 | Digital e ponteiros contam a mesma hora no screenshot. |
| E6 | Comentários em português, funções separadas, nenhuma gambiarra de contagem. |

## Veredito

- **Reprovado:** qualquer gate aberto. A volta seguinte recebe a lista exata.
- **Aprovado com ressalva:** gates fechados e alguma excelência aberta. Pode haver mais uma volta se ainda couber no limite de 8.
- **Melhor da pasta:** gates fechados, excelência fechada, e o screenshot ganha do `index-gpt.html` em leitura dos números e dos ponteiros.

## Iterações

| # | Veredito | O que faltou |
|---|---|---|
| 1 | Aprovado com ressalva | Gates de código fechados (sintaxe, 1428 partículas, glifos 5×7, mola 0,07 / 0,80, orbital, rastro 0,18). Screenshot: 1–12 legíveis, mostrador no centro, digital 16:00:38 e ponteiros na mesma hora. Falta fechar o traço dos números, afinar o brilho do segundo e dar vento de verdade nas estrelas. |
| 2 | Melhor da pasta | Glifo em `célula × 0,47`, blur do segundo em 0,4, traços entre `3,7 × célula` e `0,96 × raio`, vento de 7 px. Screenshot 16:02:54: ponteiros batem com o digital, 1–12 legíveis, três mãos distintas, céu inteiro com estrelas. Gates fechados. |
| 3 | não usada | A v2 já ganhou do GPT e do Gemini. Mais volta só arriscaria o que está certo. |
| 4 | não usada | |
| 5 | não usada | |
| 6 | não usada | |
| 7 | não usada | |
| 8 | não usada | |
