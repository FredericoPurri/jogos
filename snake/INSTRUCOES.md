# Snake (Cobrinha)

**Dificuldade:** ⭐⭐ Fácil  
**Tempo estimado:** 30–45 min  
**Descrição:** Clássico da Nokia.

## Objetivo

Controlar uma cobra que cresce ao comer comida, evitando colidir com paredes ou com o próprio corpo.

## Requisitos funcionais

- [ ] Cobra se move continuamente na direção atual
- [ ] Controles: setas ou WASD
- [ ] Comida aparece em posição aleatória livre
- [ ] Cobra cresce ao comer; pontuação aumenta
- [ ] Game over ao bater na parede ou em si mesma
- [ ] Tela de início e reinício após game over
- [ ] Velocidade aumenta gradualmente (opcional)

## Stack sugerida

- HTML5 Canvas + JavaScript
- Game loop com `requestAnimationFrame` ou `setInterval`

## Estrutura sugerida

```
snake/
├── index.html
├── style.css
├── game.js
└── INSTRUCOES.md
```

## Modelo de dados

```javascript
// Exemplo de estado
{
  cobra: [{ x: 10, y: 10 }, { x: 9, y: 10 }],
  direcao: { x: 1, y: 0 },
  comida: { x: 15, y: 10 },
  pontuacao: 0,
  grade: 20 // células por lado
}
```

## Passos de desenvolvimento

1. Desenhar grade e cobra no canvas
2. Implementar movimento a cada tick (ex.: 150ms)
3. Ler input do teclado e mudar direção (impedir inversão 180°)
4. Detectar colisão com comida → crescer + nova comida
5. Detectar colisão com parede e corpo → game over
6. Exibir pontuação e tela de reinício
7. Ajustar velocidade conforme pontuação

## Critérios de aceite

- Movimento fluido e responsivo
- Cobra não pode reverter direção instantaneamente
- Comida nunca spawna sobre a cobra
- Game over e reinício funcionam

## Extras (opcional)

- Record de pontuação (localStorage)
- Pausa
- Modo sem paredes (wrap-around)