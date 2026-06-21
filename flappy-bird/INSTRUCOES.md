# Flappy Bird Clone

**Dificuldade:** ⭐⭐ Médio  
**Tempo estimado:** 45–70 min  
**Descrição:** Pássaro voando entre canos.

## Objetivo

O jogador controla um pássaro que cai pela gravidade. Cada toque/clique aplica impulso para cima. Passar entre canos sem colidir marca pontos.

## Requisitos funcionais

- [ ] Pássaro com gravidade e impulso ao pressionar espaço/clique
- [ ] Canos em pares (superior + inferior) com gap fixo
- [ ] Canos se movem da direita para a esquerda
- [ ] Novos canos spawnam em intervalo regular
- [ ] +1 ponto ao passar por um par de canos
- [ ] Colisão com cano, chão ou teto = game over
- [ ] Tela de início e reinício
- [ ] Record de pontuação (localStorage)

## Stack sugerida

- HTML5 Canvas + JavaScript

## Estrutura sugerida

```
flappy-bird/
├── index.html
├── style.css
├── game.js
└── INSTRUCOES.md
```

## Passos de desenvolvimento

1. Configurar canvas e game loop
2. Implementar física do pássaro (gravidade + flap)
3. Criar classe/objeto `Cano` com posição X e altura do gap
4. Mover canos e remover os que saíram da tela
5. Spawn periódico de novos canos
6. Detecção de colisão (AABB — retângulos)
7. Contagem de pontos ao cruzar linha do cano
8. Estados: menu, jogando, game over
9. Persistir melhor pontuação

## Física básica

```javascript
velocidadeY += gravidade;
posicaoY += velocidadeY;
// no flap:
velocidadeY = impulso; // valor negativo
```

## Critérios de aceite

- Controles responsivos
- Colisões precisas (sem falsos positivos/negativos)
- Pontuação só conta uma vez por par de canos
- Performance estável no game loop

## Extras (opcional)

- Animação de asa do pássaro
- Dificuldade progressiva (gap menor / velocidade maior)
- Efeitos sonoros