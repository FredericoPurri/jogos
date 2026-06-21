# Jogo da Velha (Tic Tac Toe)

**Dificuldade:** ⭐ Muito fácil  
**Tempo estimado:** 20–30 min  
**Descrição:** Tabuleiro 3×3 com modo 1 jogador ou 2 jogadores.

## Objetivo

Implementar o jogo da velha com tabuleiro interativo, detecção de vitória/empate e suporte a dois modos de jogo.

## Requisitos funcionais

- [ ] Tabuleiro 3×3 clicável
- [ ] Modo 2 jogadores (X e O alternando)
- [ ] Modo 1 jogador (humano vs IA simples)
- [ ] Destacar linha vencedora
- [ ] Detectar empate quando o tabuleiro estiver cheio
- [ ] Botão para reiniciar partida
- [ ] Indicar de quem é a vez

## Stack sugerida

- HTML + CSS + JavaScript
- Estado do tabuleiro em array de 9 posições

## Estrutura sugerida

```
jogo-da-velha/
├── index.html
├── style.css
├── script.js
└── INSTRUCOES.md
```

## Passos de desenvolvimento

1. Renderizar grid 3×3 com células vazias
2. Implementar lógica de turnos (X começa)
3. Bloquear clique em células já ocupadas
4. Criar função `verificarVitoria(tabuleiro)` — checar 8 combinações vencedoras
5. Criar função `verificarEmpate(tabuleiro)`
6. Implementar IA básica (escolha aleatória de célula livre)
7. Adicionar seletor de modo (1P / 2P)
8. Estilizar estados: hover, vencedor, empate

## IA (modo 1 jogador)

Começar com IA aleatória. Depois, opcionalmente:
- Bloquear jogada vencedora do jogador
- Tentar vencer quando possível

## Critérios de aceite

- Vitória detectada em linhas, colunas e diagonais
- Empate funciona corretamente
- Jogo trava após fim da partida até reiniciar
- Modos 1P e 2P funcionam

## Extras (opcional)

- IA inteligente (minimax)
- Contador de vitórias
- Animação na vitória