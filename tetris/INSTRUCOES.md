# Tetris

**Dificuldade:** ⭐⭐⭐ Médio  
**Tempo estimado:** 80–120 min  
**Descrição:** O clássico de encaixar peças.

## Objetivo

Peças (tetrominos) caem no tabuleiro. O jogador move e rotaciona para formar linhas completas que são eliminadas, ganhando pontos.

## Requisitos funcionais

- [ ] Tabuleiro 10 colunas × 20 linhas
- [ ] 7 tetrominos clássicos (I, O, T, S, Z, J, L)
- [ ] Peça cai automaticamente com velocidade crescente
- [ ] Controles: mover esquerda/direita, rotacionar, queda rápida (soft/hard drop)
- [ ] Colisão com chão, paredes e blocos fixos
- [ ] Linha completa é removida; linhas acima descem
- [ ] Pontuação por linhas (mais pontos por múltiplas linhas)
- [ ] Game over quando nova peça não cabe no topo
- [ ] Próxima peça visível (preview)
- [ ] Pausa e reinício

## Stack sugerida

- HTML5 Canvas + JavaScript

## Estrutura sugerida

```
tetris/
├── index.html
├── style.css
├── game.js
├── pieces.js    # definições dos tetrominos
└── INSTRUCOES.md
```

## Representação de peças

```javascript
// Cada peça: matriz de rotação ou array de blocos relativos
const TETROMINOS = {
  I: [[1,1,1,1]],
  O: [[1,1],[1,1]],
  T: [[0,1,0],[1,1,1]],
  // ...
};
```

## Passos de desenvolvimento

1. Criar tabuleiro lógico (matriz) e renderização
2. Definir os 7 tetrominos com cores distintas
3. Implementar spawn de peça no topo central
4. Game loop com queda automática por timer
5. Movimento lateral com verificação de colisão
6. Rotação com wall kicks básicos (ou rotação simples com teste de colisão)
7. Fixar peça ao tocar fundo/blocos → converter em blocos estáticos
8. Verificar e limpar linhas completas
9. Spawn próxima peça; verificar game over
10. Aumentar velocidade por nível / linhas eliminadas
11. Exibir pontuação, nível e próxima peça

## Pontuação clássica (referência)

- 1 linha: 100 × nível
- 2 linhas: 300 × nível
- 3 linhas: 500 × nível
- 4 linhas (Tetris): 800 × nível

## Critérios de aceite

- Rotação e movimento sem sobrepor blocos
- Linhas eliminadas corretamente (incluindo múltiplas simultâneas)
- Velocidade aumenta progressivamente
- Game over confiável

## Extras (opcional)

- Hold (guardar peça)
- Ghost piece (sombra da posição final)
- Sons e música