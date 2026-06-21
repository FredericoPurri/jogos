# Abyssal Defense — Plano de Evolução

> Documento de planejamento (não é código).  
> Objetivo: evoluir o jogo mantendo a identidade **dark fantasy premium** que já funciona hoje.  
> **Última revisão:** junho/2026 — pós v1.2 (Endless 2.0 implementado).

---

## 1. Estado atual (v1.2 — junho/2026)

### Resumo executivo

O jogo evoluiu de v1.1 para **v1.2** com o redesign do **Endless 2.0** (mapa fixo, escalada exponencial, marcos de recompensa), dois novos inimigos (Espelho, Parasita) e wave preview aprimorado. Campanha e UX premium permanecem sólidos.

---

### O que já temos e vale preservar

| Pilar | Situação atual |
|-------|------------------|
| **Torres** | 8 tipos elementais com 3 upgrades cada + posicionamento livre |
| **Sinergias** | 4 combinações com bônus de dano + painel lateral com dicas |
| **Inimigos** | 14 tipos + boss multi-fase (incl. Espelho, Parasita) |
| **Mapas** | 3 layouts — escolha fixa no Endless |
| **Modos** | Campanha 12 fases + **Endless 2.0** (arena fixa, escalada exponencial) |
| **Meta** | Essência persistente + 6 upgrades permanentes |
| **UX** | Tutorial, preview alcance verde/vermelho, wave preview, resumo pós-partida |
| **Visual** | Container glassmorphism, paleta neon, partículas, boss bar, screen shake |

> Catálogo completo de torres/inimigos/bosses: ver **`IMPROVEMENTS.md`**.

---

### Implementado em v1.1

| Item | Status | Notas |
|------|--------|-------|
| **A1–A5** Tutorial, preview, sinergias, resumo, wave preview | ✅ | UX completa |
| **B1** Boss multi-fase | ✅ | 3 fases, telegraph 2s, barra fixa |
| Layout premium + posicionamento livre | ✅ | Container glassmorphism, verde/vermelho |

### Implementado em v1.2 ✅

| Item | Status | Notas |
|------|--------|-------|
| **E1** Mapa fixo Endless | ✅ | Seleção de mapa no lobby; sem troca na run |
| **E2** Escalada exponencial | ✅ | `10×1.08^wave` inimigos (cap 70), HP/vel/spawn escalam |
| **E3** Bosses intercalados | ✅ | Mini-boss wave 8, boss wave 16; mutador wave 24+ |
| **E4** Marcos de recompensa | ✅ | Wave 10/15/20/25: ouro, vida, essência, respec 100% |
| Leaderboard por mapa | ✅ | `endlessBestByMap` (void/spiral/crypt) |
| **B2** Espelho + Parasita | ✅ | Reflect 20% + debuff ROF 5s |
| Wave preview aprimorado | ✅ | Tags Elite/Boss, contagem, ícones de ameaça |
| Remoção troca mapa 5 waves | ✅ | Build persiste até derrota |

### Pendente / próxima entrega (v1.3)

| Item | Status |
|------|--------|
| **A6** Repetir última build | ⬜ Pendente |
| **B2** Profeta (3º inimigo) | ⬜ Pendente |
| **B3** Torre do Vazio | ⬜ Pendente |
| **B4** Mutações de mapa | ⬜ Pendente |
| **C1–C4** Meta expandida, conquistas, diário, classes | ⬜ Pendente |
| **D1–D4** Áudio premium, modularização, editor, novos mapas | ⬜ Pendente |
| Escolha de recompensa no marco 15 (vida vs upgrade) | ⬜ QoL |

---

### Pontos fortes percebidos pelo jogador

- Sensação de **estratégia elemental** (não é só “colocar torre e atirar”)
- **Progressão** mesmo ao perder (Essência)
- **Polish visual** acima da média dos jogos do hub
- Campanha com **curva de dificuldade** e boss de fechamento
- **Posicionamento livre** aumenta expressão estratégica
- **Clareza de informação** (wave preview, sinergias, resumo) reduz frustração

---

### Feedback do jogador — resolvido em v1.2 ✅

> **Endless mode ficava ruim por trocar de mapa toda hora.**

**Solução implementada:**
- Jogador **escolhe o mapa** no lobby Endless e permanece nele.
- **Torres nunca são resetadas** durante a run.
- Dificuldade sobe via fórmulas exponenciais (quantidade, HP, velocidade, spawn).
- Bosses nas waves 8/16/24+ como marcos, sem interromper a build.
- Recompensas nos marcos 10/15/20/25 substituem o antigo reset de mapa.

---

### Lacunas conhecidas (oportunidades)

| Lacuna | Prioridade |
|--------|------------|
| ~~Endless com troca de mapa~~ | ✅ Resolvido v1.2 |
| ~~Leaderboard por mapa~~ | ✅ Resolvido v1.2 |
| Profeta + mutações de mapa | 🟡 Média |
| Áudio minimalista (beeps) | 🟡 Média |
| Arquivo único `index.html` — limite de escala | 🟡 Média |
| Conquistas e metas semanais | 🟢 Baixa (v1.2+) |
| A6 — repetir build favorita | 🟢 Baixa |

---

## 2. Visão de produto (v2.0)

**Frase norte:** *"O melhor tower defense do hub — profundo, bonito e com replay infinito."*

### Pilares de evolução

1. **Profundidade estratégica** — mais decisões por wave, não só mais HP nos inimigos
2. **Fantasia do Abismo** — lore, nomes, eventos narrativos entre fases
3. **Sensação de progressão** — desbloqueios, coleção, conquistas
4. **Clareza** — jogador entende *por que* perdeu e *o que* tentar na próxima run
5. **Modularidade técnica** — preparar o código para crescer sem reescrever tudo
6. **Endless como endgame** — uma arena, uma build, escalada infinita *(novo pilar)*

---

## 3. Roadmap por fases

Ordem sugerida atualizada: **E (Endless) → B → C → D**.

---

### Fase E — Endless 2.0 ✅ Concluída (v1.2)

#### E1 — Mapa fixo na run ✅

- Lobby Endless com grid de 3 mapas + recorde por arena.
- Troca de mapa a cada 5 waves **removida**.
- Torres persistem até derrota.
- `endlessBestByMap` salvo no localStorage.

#### E2 — Escalada exponencial ✅

| Dimensão | Implementado |
|----------|--------------|
| Quantidade | `floor(10 × 1.08^wave)`, cap 70 |
| HP | `1 + wave×0.06 + floor(wave/10)×0.15` |
| Velocidade | `1 + min(wave×0.02, 0.8)` |
| Spawn | `max(0.25s, base × 0.97^wave)` |
| Ouro/kill | `+floor(wave/5)` bônus por inimigo |

#### E3 — Bosses intercalados ✅

| Wave | Evento |
|------|--------|
| 8, 24, 40… | Mini-boss (×0.6 HP) |
| 16, 32, 48… | Boss completo (escala crescente) |
| 24+ | Mutador: 4 summons em vez de 2 |
| 5, 10, 15… | Elite wave — inimigos duros garantidos |

#### E4 — Marcos de recompensa ✅

| Marco | Recompensa |
|-------|------------|
| Wave 10 | +50 ouro |
| Wave 15 | +1 vida |
| Wave 20 | +5 Essência bônus ao fim |
| Wave 25 | 1 venda com reembolso 100% |

---

### Fase A — Qualidade de vida e clareza

*Maioria concluída em v1.1.*

| # | Ideia | Status | Critério de pronto |
|---|-------|--------|-------------------|
| A1 | Tutorial em 3 passos | ✅ | Fase 1 sem texto externo |
| A2 | Preview de alcance | ✅ | Círculo fantasma no cursor |
| A3 | Painel de sinergias | ✅ | Dicas visíveis na lateral |
| A4 | Resumo pós-partida | ✅ | Stats da última run |
| A5 | Preview da próxima wave | ✅ | Lista legível antes de Iniciar Wave |
| A6 | Salvar build favorita | ⬜ | Repetir posições na campanha |

---

### Fase B — Conteúdo e combate (2–4 sessões)

#### B1 — Boss multi-fase ✅ Concluído

| Fase | % HP | Mecânica | Status |
|------|------|----------|--------|
| I — Despertar | 100→70% | Invoca 2 sombras / 15s | ✅ |
| II — Escudo Abissal | 70→35% | Escudo 40% HP + regen | ✅ |
| III — Fúria | 35→0% | +55% vel, imune slow, +25% armor | ✅ |

Extras implementados: barra fixa, telegraph 2s, banner, shake.

Extras pendentes: recompensa extra de Essência por fase (primeira vez).

#### B2 — Novos inimigos (3 sugeridos)

| Inimigo | Mecânica | Função estratégica |
|---------|----------|-------------------|
| **Espelho** | Reflete % do dano em torre próxima | Pune sniper spam |
| **Parasita** | Ao morrer: -rate of fire 5s | Força diversificação |
| **Profeta** | Buff +vel / +armadura em aura | Alvo prioritário tardio |

*Priorizar após Endless 2.0 — complementam waves longas.*

#### B3 — Nova torre: **Vazio** (desbloqueável)

- Marca do vazio: +X% dano elemental em inimigos marcados
- Sinergia: `void + poison` → Corrupção
- Desbloqueio: fase 8 ou Essência

#### B4 — Modificadores de mapa

Aplicar em **Campanha tardia** e como **mutadores opcionais no Endless** (não como troca de mapa):

| Mapa | Mutação exemplo |
|------|-----------------|
| Vazio Profundo | Névoa: -10% alcance no canto esquerdo |
| Espiral Abissal | Corrente: fly +20% velocidade |
| Criptas Sombrias | Eco: cada 4ª wave repete 30% dos inimigos |

---

### Fase C — Meta-progressão e replay (2–3 sessões)

#### C1 — Árvore de Essência expandida
#### C2 — Conquistas (15–20) — incluir `Endless 20`, `Endless 30 por mapa`
#### C3 — Desafios diários — seed fixa por mapa escolhido
#### C4 — Perfil do Guardião (Piromante, Geomante, Ocultista)

---

### Fase D — Polish premium e escala técnica (3+ sessões)

#### D1 — Identidade audiovisual
#### D2 — Refatoração modular (`towers.js`, `enemies.js`, etc.)
#### D3 — Editor de mapas (`?editor=1`)
#### D4 — Novos mapas (meta: 6 total)

---

## 4. Ideias extras (backlog / versão 3.0)

- Co-op local
- Torres malditas (buff/debuff global)
- Eventos narrativos estilo FTL
- Modo Pesadelo
- Integração hub (card mostra endless por mapa)
- Agente Grok consultor de build

---

## 5. Priorização MoSCoW (atualizada)

### Must have (v1.3 — próxima entrega)

1. Conquistas básicas (C2 — 10 primeiras)
2. Profeta (B2 — 3º inimigo)
3. Mutação de mapa opcional no Endless (B4)
4. A6 — repetir última build (campanha)

### Should have (v1.3–v1.4)

5. Torre do Vazio (B3)
6. Escolha de recompensa no marco 15
7. Desafio diário (C3)
8. Essência bônus por fase de boss (completar B1)

### Concluído v1.2 ✅

- Endless 2.0 completo (E1–E4)
- Espelho + Parasita (B2 parcial)
- Leaderboard por mapa
- Wave preview aprimorado

### Could have (v1.3–v1.4)

9. Torre do Vazio (B3)
10. Desafio diário (C3)
11. Árvore de Essência expandida (C1)
12. Essência bônus por fase de boss (completar B1)

### Won't have (por enquanto)

- ~~Troca de mapa no Endless~~ (removido v1.2)
- Multiplayer online
- Monetização / IAP
- Sprites pixel art externos

### Concluído (v1.1) ✅

- Tutorial (A1), preview alcance (A2), sinergias UI (A3), resumo (A4), wave preview (A5)
- Boss multi-fase (B1)
- Visual premium + posicionamento livre

---

## 6. Balanceamento — princípios

1. **Nenhuma torre obrigatória** — toda fase vencível com ≥ 3 composições
2. **Counter, não hard counter** — stealth forte, mas não imune
3. **Economia** — ouro para 1–2 experimentos nas primeiras 6 fases
4. **Essência** — 1 meta relevante a cada 2–3 runs (casual)
5. **Endless** — wave 15+ exige sinergia; wave 25+ exige adaptação ativa
6. **Endless: build é sagrada** — nunca resetar torres sem consentimento do jogador *(novo)*

### Métricas para validar

- Wave máxima por mapa (3 leaderboards)
- Torre mais comprada / mais letal por run
- % de vazamentos por tipo de inimigo
- Tempo médio por fase / por 10 waves endless
- Taxa de abandono após wave 5 (antes vs depois do redesign)

---

## 7. Riscos e mitigações

| Risco | Mitigação |
|-------|-----------|
| Endless exponencial impossível | Cap de quantidade; soft cap de velocidade; marcos de recompensa |
| Waves longas = lag | Cap 70 inimigos simultâneos; acima disso, HP++ |
| Build dominante no endless | Elite waves com composições que forçam counters |
| Arquivo único vira bola de lama | D2 antes de B2 + novos mapas |
| Scope creep | E1–E4 como bloco único v1.2; não misturar com D1 |

---

## 8. Proposta de entrega incremental

```
v1.0  ████████████████████  Baseline ✅
v1.1  ████████████████████  UX + visual + boss ✅
v1.2  ████████████████████  Endless 2.0 + Espelho/Parasita ✅
v1.3  ░░░░░░░░░░░░░░░░░░░░  Conquistas + Profeta + mutações
v1.4  ░░░░░░░░░░░░░░░░░░░░  Torre Vazio + diário + meta expandida
v2.0  ░░░░░░░░░░░░░░░░░░░░  6 mapas + áudio premium + modularização
```

---

## 9. Próximo passo sugerido (código)

Priorizar **v1.3**:

1. **C2** — 10 conquistas (incl. `Endless 20` por mapa)
2. **B2** — Profeta (aura buff)
3. **B4** — Mutação opcional escolhida no início do Endless
4. **A6** — Repetir última build na campanha

Consultar **`IMPROVEMENTS.md`** para stats e fórmulas do Endless 2.0.

---

## 10. Sugestões estratégicas (resumo)

### Endless redesenhado
- Uma arena, uma build, dificuldade infinita — o jogador *domina* o mapa em vez de reaprender.
- Bosses a cada 8/16 waves como "chefes de checkpoint".
- Recompensas nos marcos substituem a antiga troca de mapa.

### Novos conteúdos que complementam
- **Espelho, Parasita, Profeta** — punem builds estáticas em waves 20+.
- **Arqui-Sombra** (boss endless) — copia a build do jogador, força variedade.
- **Mutações benéficas** nos marcos — escolha do jogador, não RNG punitivo.

### Estratégia em waves longas
- Cap de entidades + elite modifiers a cada 5 waves.
- Decision windows (ouro vs vida vs upgrade).
- Respec limitado (1 grátis / 10 waves).
- Wave preview sempre honesto — jogador nunca surpreendido.

---

*Documento criado em junho/2026 — revisado pós v1.1 · Abyssal Defense · Arcade Hub*