# Adivinhe o Número

**Dificuldade:** ⭐ Muito fácil  
**Tempo estimado:** 10 min  
**Descrição:** O PC pensa num número e você tenta acertar.

## Objetivo

O computador sorteia um número secreto dentro de um intervalo. O jogador tenta adivinhar recebendo dicas "maior" ou "menor" até acertar.

## Requisitos funcionais

- [ ] Definir intervalo (ex.: 1 a 100)
- [ ] Sortear número secreto ao iniciar
- [ ] Campo de entrada para o palpite do jogador
- [ ] Feedback: "Muito alto", "Muito baixo" ou "Correto!"
- [ ] Contar número de tentativas
- [ ] Botão para novo jogo
- [ ] (Opcional) Escolher dificuldade (intervalo maior = mais difícil)

## Stack sugerida

- HTML + CSS + JavaScript
- Ou Python no terminal

## Estrutura sugerida

```
adivinhe-o-numero/
├── index.html
├── style.css
├── script.js
└── INSTRUCOES.md
```

## Passos de desenvolvimento

1. Sortear número com `Math.floor(Math.random() * (max - min + 1)) + min`
2. Criar formulário com input e botão "Adivinhar"
3. Validar entrada (número inteiro dentro do intervalo)
4. Comparar palpite com número secreto e exibir dica
5. Incrementar contador de tentativas
6. Ao acertar, exibir mensagem de vitória com total de tentativas
7. Implementar reinício com novo número sorteado

## Critérios de aceite

- Dicas corretas em todas as tentativas
- Entrada inválida tratada com mensagem amigável
- Contador de tentativas preciso
- Novo jogo gera novo número

## Extras (opcional)

- Histórico de palpites anteriores
- Limite máximo de tentativas
- Timer / cronômetro