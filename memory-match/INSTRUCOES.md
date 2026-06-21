# Memory Match (Jogo da Memória)

**Dificuldade:** ⭐⭐ Fácil  
**Tempo estimado:** 40–50 min  
**Descrição:** Virar cartas e achar os pares.

## Objetivo

Tabuleiro com cartas viradas para baixo. O jogador vira duas por vez tentando encontrar pares iguais.

## Requisitos funcionais

- [ ] Grade configurável (ex.: 4×4 = 8 pares)
- [ ] Cartas embaralhadas ao iniciar
- [ ] Virar no máximo 2 cartas por vez
- [ ] Par correto: cartas permanecem abertas
- [ ] Par errado: cartas viram de volta após breve delay
- [ ] Contador de jogadas (tentativas)
- [ ] Cronômetro (opcional)
- [ ] Tela de vitória ao encontrar todos os pares

## Stack sugerida

- HTML + CSS + JavaScript
- Animação CSS para flip das cartas

## Estrutura sugerida

```
memory-match/
├── index.html
├── style.css
├── game.js
└── INSTRUCOES.md
```

## Passos de desenvolvimento

1. Definir conjunto de pares (emojis, ícones ou imagens)
2. Duplicar e embaralhar array de cartas (Fisher-Yates)
3. Renderizar grid com estado `virada` / `encontrada`
4. Lógica de seleção: primeira carta → segunda carta → comparar
5. Bloquear cliques durante animação de erro
6. Marcar pares encontrados e verificar vitória
7. Exibir jogadas e tempo na interface

## Algoritmo de embaralhamento

```javascript
function embaralhar(array) {
  for (let i = array.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [array[i], array[j]] = [array[j], array[i]];
  }
  return array;
}
```

## Critérios de aceite

- Sem pares visíveis no início
- Duas cartas abertas simultaneamente no máximo
- Pares corretos ficam permanentes
- Vitória detectada corretamente

## Extras (opcional)

- Níveis de dificuldade (4×4, 6×6)
- Ranking por menos jogadas
- Tema visual (animais, frutas, etc.)