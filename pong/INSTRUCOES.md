# Pong

**Dificuldade:** ⭐⭐ Fácil  
**Tempo estimado:** 25–40 min  
**Descrição:** Tênis de mesa com 1 ou 2 jogadores.

## Objetivo

Recriar o clássico Pong: duas raquetes, uma bola e placar. Suportar modo solo (vs IA) e modo local para 2 jogadores.

## Requisitos funcionais

- [ ] Duas raquetes verticais nas laterais
- [ ] Bola se move e rebate nas raquetes e no topo/fundo
- [ ] Ponto quando a bola passa por uma raquete
- [ ] Placar até N pontos (ex.: 5 ou 11)
- [ ] Modo 1 jogador: raquete direita controlada por IA
- [ ] Modo 2 jogadores: W/S (esquerda) e setas (direita)
- [ ] Reinício após vitória

## Stack sugerida

- HTML5 Canvas + JavaScript

## Estrutura sugerida

```
pong/
├── index.html
├── style.css
├── game.js
└── INSTRUCOES.md
```

## Passos de desenvolvimento

1. Desenhar campo, raquetes e bola
2. Mover raquetes com teclado (limitar dentro da tela)
3. Implementar física da bola (velocidade, direção)
4. Colisão bola ↔ raquete (ajustar ângulo conforme ponto de impacto)
5. Colisão bola ↔ topo/fundo
6. Detectar gol e atualizar placar
7. IA simples: seguir posição Y da bola com delay
8. Tela de vitória e reinício

## Física básica

- Ao rebater na raquete, inverter `velocidadeX` e opcionalmente ajustar `velocidadeY` baseado no offset do impacto
- Aumentar velocidade levemente a cada rebote (opcional)

## Critérios de aceite

- Bola não atravessa raquetes
- Placar correto
- Ambos os modos jogáveis
- Controles suaves

## Extras (opcional)

- Contagem regressiva antes do saque
- Efeito sonoro nos rebotes
- Dificuldade da IA ajustável