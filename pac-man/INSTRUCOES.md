# Pac-Man simples

**Dificuldade:** ⭐⭐⭐ Avançado  
**Tempo estimado:** 90–150 min  
**Descrição:** Versão reduzida do clássico.

## Objetivo

Implementar uma versão simplificada do Pac-Man: labirinto, pac-man coletando pontos, fantasmas com IA básica, power pellets e estados de vulnerabilidade.

## Requisitos funcionais

- [ ] Labirinto em grid (tiles: parede, caminho, ponto, power pellet)
- [ ] Pac-Man se move nos corredores (4 direções)
- [ ] Animação básica de boca ao mover
- [ ] Coletar pontos (+10) e power pellets (+50)
- [ ] 2–4 fantasmas com movimento autônomo
- [ ] Power pellet: fantasmas ficam vulneráveis por tempo limitado
- [ ] Comer fantasma vulnerável = bônus
- [ ] Colisão com fantasma normal = perder vida
- [ ] Vitória ao limpar todos os pontos
- [ ] Game over ao zerar vidas
- [ ] Reinício de fase

## Stack sugerida

- HTML5 Canvas + JavaScript
- Grid baseado em tiles (não pixel a pixel livre)

## Estrutura sugerida

```
pac-man/
├── index.html
├── style.css
├── game.js
├── map.js         # layout do labirinto
├── ghost.js       # lógica dos fantasmas
└── INSTRUCOES.md
```

## Representação do mapa

```javascript
// 0 = caminho, 1 = parede, 2 = ponto, 3 = power pellet
const MAPA = [
  [1,1,1,1,1,1,1],
  [1,2,2,2,2,2,1],
  [1,3,1,2,1,2,1],
  // ...
];
```

## Passos de desenvolvimento

1. Definir mapa em tile grid e renderizar labirinto
2. Posicionar Pac-Man com movimento direcional em grid
3. Implementar buffer de input (próxima direção desejada)
4. Coletar pontos ao passar por células com ponto/pellet
5. Criar fantasmas com spawn e movimento em grid
6. IA básica dos fantasmas:
   - Escolher direção válida aleatória em cruzamentos
   - Ou perseguir Pac-Man quando próximo
7. Implementar power pellet → modo frightened (fantasmas vulneráveis)
8. Colisão Pac-Man ↔ fantasma (vulnerável vs normal)
9. Contagem de pontos, vidas e vitória/derrota
10. Reset de posições ao perder vida

## Estados do fantasma (simplificado)

- **Chase:** persegue ou patrulha
- **Frightened:** foge ou se move aleatoriamente; pode ser comido

## Critérios de aceite

- Pac-Man não atravessa paredes
- Pontos removidos do mapa ao coletar
- Fantasmas respeitam paredes
- Power pellet ativa modo vulnerável com timer
- Vitória e game over funcionam

## Extras (opcional)

- Frutas bônus temporárias
- IA mais fiel ao original (BFS para perseguição)
- Múltiplos níveis
- Sons clássicos