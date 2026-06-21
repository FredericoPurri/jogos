# 2048

**Dificuldade:** ⭐⭐ Médio  
**Tempo estimado:** 50–80 min  
**Descrição:** Juntar números até 2048.

## Objetivo

Tabuleiro 4×4. O jogador desliza blocos numerados em quatro direções; blocos iguais que colidem se fundem. Objetivo: criar o bloco 2048.

## Requisitos funcionais

- [ ] Grade 4×4
- [ ] Movimento em 4 direções (setas ou swipe em mobile)
- [ ] Blocos iguais adjacentes no sentido do movimento se combinam (ex.: 2+2=4)
- [ ] Cada combinação rende pontos
- [ ] Após cada movimento válido, spawn de novo bloco (2 ou 4)
- [ ] Detectar game over (sem movimentos possíveis)
- [ ] Detectar vitória ao atingir 2048 (com opção de continuar)
- [ ] Botão reiniciar

## Stack sugerida

- HTML + CSS + JavaScript
- Animações CSS opcionais para transição de blocos

## Estrutura sugerida

```
2048/
├── index.html
├── style.css
├── game.js
└── INSTRUCOES.md
```

## Passos de desenvolvimento

1. Representar tabuleiro como matriz 4×4
2. Iniciar com 2 blocos aleatórios
3. Implementar deslizamento por linha/coluna (compactar zeros)
4. Implementar fusão: percorrer na direção e combinar pares iguais **uma vez por movimento**
5. Verificar se houve mudança no tabuleiro (movimento inválido não spawna bloco)
6. Spawnar bloco 2 (90%) ou 4 (10%) em célula vazia aleatória
7. Renderizar blocos com cores por valor
8. Implementar `podeMover(tabuleiro)` para game over
9. Exibir pontuação e melhor pontuação

## Regra de fusão importante

Em uma linha `[2, 2, 2, 0]` movendo para esquerda → `[4, 2, 0, 0]` (não `[4, 4, 0, 0]`)

## Critérios de aceite

- Fusão correta em todas as direções
- Apenas um merge por bloco por movimento
- Spawn só após movimento válido
- Game over detectado corretamente

## Extras (opcional)

- Desfazer último movimento
- Suporte a touch/swipe
- Tabuleiro 5×5