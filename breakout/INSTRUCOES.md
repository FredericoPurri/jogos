# Breakout / Arkanoid

**Dificuldade:** ⭐⭐ Médio  
**Tempo estimado:** 50–70 min  
**Descrição:** Quebrar blocos com bola e raquete.

## Objetivo

Controlar uma raquete na parte inferior para rebater a bola e destruir todos os blocos no topo da tela.

## Requisitos funcionais

- [ ] Raquete controlada pelo mouse ou setas
- [ ] Bola se move e rebate em paredes, raquete e blocos
- [ ] Blocos destruídos ao serem atingidos (+pontos)
- [ ] Perder vida quando a bola cai abaixo da raquete
- [ ] Sistema de vidas (ex.: 3)
- [ ] Vitória ao destruir todos os blocos
- [ ] Game over ao zerar vidas
- [ ] Reinício de nível / jogo

## Stack sugerida

- HTML5 Canvas + JavaScript

## Estrutura sugerida

```
breakout/
├── index.html
├── style.css
├── game.js
└── INSTRUCOES.md
```

## Passos de desenvolvimento

1. Desenhar raquete, bola e grid de blocos
2. Mover raquete com mouse/teclado
3. Iniciar bola presa à raquete ou em movimento após espaço
4. Física da bola com colisões:
   - Paredes laterais e topo: inverter `vx`
   - Raquete: inverter `vy`, ajustar `vx` pelo ponto de impacto
   - Bloco: destruir, inverter direção, adicionar pontos
5. Detectar bola fora da tela (perder vida)
6. Verificar vitória (blocos restantes === 0)
7. Tela de game over e vitória

## Layout de blocos

```javascript
// Exemplo: 8 colunas × 5 linhas
const blocos = [];
for (let linha = 0; linha < 5; linha++) {
  for (let col = 0; col < 8; col++) {
    blocos.push({ x, y, largura, altura, ativo: true, pontos: 10 });
  }
}
```

## Critérios de aceite

- Colisões confiáveis (sem bola atravessando blocos)
- Raquete não deixa a bola sair da tela lateralmente sem rebater
- Vidas e pontuação corretas
- Nível reinicia corretamente

## Extras (opcional)

- Blocos especiais (indestrutíveis, multi-hit)
- Power-ups (raquete maior, multi-bola)
- Múltiplos níveis com layouts diferentes