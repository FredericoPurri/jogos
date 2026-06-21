# Whack-a-Mole (Bata no Toupeira)

**Dificuldade:** ⭐⭐ Fácil  
**Tempo estimado:** 25–35 min  
**Descrição:** Bata nos moles que aparecem.

## Objetivo

Toupeiras aparecem aleatoriamente em buracos. O jogador deve clicá-las antes que desapareçam para marcar pontos dentro de um tempo limite.

## Requisitos funcionais

- [ ] Grade de buracos (ex.: 3×3 ou 4×4)
- [ ] Toupeira aparece aleatoriamente por tempo limitado
- [ ] Clique na toupeira ativa = +1 ponto
- [ ] Clique vazio ou em buraco sem toupeira = sem penalidade (ou -1, opcional)
- [ ] Timer de rodada (ex.: 30 segundos)
- [ ] Tela inicial e tela de resultado com pontuação final
- [ ] Dificuldade crescente (aparecem mais rápido com o tempo)

## Stack sugerida

- HTML + CSS + JavaScript (DOM)
- Ou Canvas

## Estrutura sugerida

```
whack-a-mole/
├── index.html
├── style.css
├── game.js
└── INSTRUCOES.md
```

## Passos de desenvolvimento

1. Criar grid de buracos com elementos clicáveis
2. Implementar spawn aleatório de toupeira (apenas 1 por vez ou múltiplas)
3. Timer de visibilidade da toupeira (ex.: 800ms–1500ms)
4. Handler de clique: verificar se há toupeira ativa no buraco
5. Cronômetro regressivo da partida
6. Encerrar jogo ao zerar tempo e exibir score
7. Aumentar frequência de spawn conforme o tempo passa

## Critérios de aceite

- Toupeiras aparecem e somem corretamente
- Apenas cliques válidos contam pontos
- Timer preciso
- Reinício funciona

## Extras (opcional)

- Animação de entrada/saída da toupeira
- Combo por acertos consecutivos
- Record local