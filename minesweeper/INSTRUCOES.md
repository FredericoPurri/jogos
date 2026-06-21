# Minesweeper (Campo Minado)

**Dificuldade:** ⭐⭐⭐ Médio  
**Tempo estimado:** 60–90 min  
**Descrição:** Clássico do Windows.

## Objetivo

Revelar células de um campo minado sem clicar em minas. Números indicam quantas minas existem nas células adjacentes. Marcar minas suspeitas com bandeiras.

## Requisitos funcionais

- [ ] Tabuleiro configurável (ex.: 9×9 com 10 minas)
- [ ] Clique esquerdo revela célula
- [ ] Clique direito alterna bandeira
- [ ] Números de 1–8 indicam minas vizinhas
- [ ] Células vazias (0) revelam vizinhas automaticamente (flood fill)
- [ ] Game over ao clicar em mina
- [ ] Vitória ao revelar todas as células sem mina
- [ ] Contador de minas restantes
- [ ] Cronômetro
- [ ] Primeiro clique nunca é mina

## Stack sugerida

- HTML + CSS + JavaScript

## Estrutura sugerida

```
minesweeper/
├── index.html
├── style.css
├── game.js
└── INSTRUCOES.md
```

## Modelo de célula

```javascript
{
  temMina: false,
  revelada: false,
  bandeira: false,
  minasVizinhas: 0
}
```

## Passos de desenvolvimento

1. Criar grid e estado de cada célula
2. Posicionar minas aleatoriamente **após** o primeiro clique (garantir segurança)
3. Calcular `minasVizinhas` para cada célula
4. Implementar revelação com flood fill recursivo para células 0
5. Implementar toggle de bandeira
6. Atualizar contador de minas (total - bandeiras)
7. Detectar vitória e derrota
8. Revelar todas as minas ao perder
9. Botão reiniciar

## Flood fill (células vazias)

Ao revelar célula com 0 minas vizinhas, revelar recursivamente todas as vizinhas não reveladas e sem bandeira.

## Critérios de aceite

- Primeiro clique sempre seguro
- Números corretos em todo o tabuleiro
- Flood fill funciona em áreas grandes
- Bandeiras não podem ser reveladas por clique esquerdo
- Vitória só quando todas as células seguras estão reveladas

## Extras (opcional)

- Níveis: iniciante, intermediário, expert
- Question mark além de bandeira
- Melhor tempo por dificuldade