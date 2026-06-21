# Pedra, Papel e Tesoura

**Dificuldade:** ⭐ Muito fácil  
**Tempo estimado:** 10–15 min  
**Descrição:** Clássico contra o computador.

## Objetivo

Criar um jogo onde o jogador escolhe pedra, papel ou tesoura e o computador escolhe aleatoriamente. Exibir o resultado de cada rodada e manter placar.

## Requisitos funcionais

- [ ] Jogador escolhe entre Pedra, Papel ou Tesoura (botões ou teclas)
- [ ] Computador escolhe aleatoriamente
- [ ] Exibir escolhas de ambos e o vencedor da rodada
- [ ] Placar: vitórias do jogador, vitórias do PC e empates
- [ ] Botão para jogar novamente / reiniciar placar

## Regras de vitória

- Pedra vence Tesoura
- Tesoura vence Papel
- Papel vence Pedra
- Mesma escolha = empate

## Stack sugerida

- HTML + CSS + JavaScript (vanilla)
- Ou Python com interface no terminal

## Estrutura sugerida

```
pedra-papel-tesoura/
├── index.html
├── style.css
├── script.js
└── INSTRUCOES.md
```

## Passos de desenvolvimento

1. Criar interface com 3 botões de escolha
2. Implementar função que sorteia a jogada do computador
3. Implementar lógica de comparação (`determinarVencedor(jogador, pc)`)
4. Atualizar placar na tela após cada rodada
5. Adicionar feedback visual (cores, ícones ou emojis)
6. Testar todos os 9 cenários possíveis (3×3 combinações)

## Critérios de aceite

- Todas as regras de vitória funcionam corretamente
- Placar persiste durante a sessão
- Interface clara e responsiva
- Sem erros no console

## Extras (opcional)

- Melhor de 5 ou melhor de 10
- Animação na escolha
- Histórico das últimas jogadas