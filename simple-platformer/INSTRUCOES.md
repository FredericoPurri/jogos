# Simple Platformer

**Dificuldade:** ⭐⭐⭐ Médio  
**Tempo estimado:** 70–120 min  
**Descrição:** Personagem pulando plataformas.

## Objetivo

Criar um platformer 2D simples com personagem que anda, pula, sofre gravidade e interage com plataformas e obstáculos.

## Requisitos funcionais

- [ ] Personagem com movimento horizontal (A/D ou setas)
- [ ] Pulo com gravidade realista
- [ ] Plataformas sólidas (colisão por cima)
- [ ] Limites do nível (não cair infinitamente = respawn ou game over)
- [ ] Pelo menos 1 objetivo (chegar à bandeira / saída)
- [ ] Câmera que segue o jogador (opcional mas recomendado)
- [ ] Reinício do nível

## Stack sugerida

- HTML5 Canvas + JavaScript
- Ou Phaser.js (opcional, para facilitar física)

## Estrutura sugerida

```
simple-platformer/
├── index.html
├── style.css
├── game.js
├── levels.js      # dados do nível
└── INSTRUCOES.md
```

## Passos de desenvolvimento

1. Definir entidade `Jogador` com posição, velocidade e no-chão
2. Aplicar gravidade e movimento horizontal a cada frame
3. Ler input e aplicar velocidade horizontal + pulo (só se `noChao`)
4. Definir plataformas como retângulos estáticos
5. Implementar AABB collision:
   - Resolver colisão vertical (aterrissar em plataforma)
   - Resolver colisão horizontal (não atravessar laterais)
6. Criar nível com plataformas em diferentes alturas
7. Adicionar meta (bandeira) com detecção de vitória
8. Implementar respawn ao cair do mapa
9. (Opcional) Câmera com offset baseado na posição do jogador

## Física básica

```javascript
velocidadeY += GRAVIDADE;
// após mover:
if (colidiuComPlataformaPorCima) {
  velocidadeY = 0;
  noChao = true;
}
```

## Critérios de aceite

- Jogador não atravessa plataformas
- Pulo só funciona no chão
- Vitória ao tocar a meta
- Movimento fluido a 60fps

## Extras (opcional)

- Inimigos patrulhando
- Moedas coletáveis
- Múltiplos níveis
- Partículas ao pousar