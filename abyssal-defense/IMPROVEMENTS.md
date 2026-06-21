# Abyssal Defense — Catálogo de Conteúdo e Melhorias

> Referência detalhada do estado do jogo (junho/2026).  
> Objetivo: facilitar balanceamento, novos conteúdos e decisões de design sem reler o código.

---

## Índice

1. [Torres](#1-torres)
2. [Sinergias](#2-sinergias)
3. [Inimigos](#3-inimigos)
4. [Bosses](#4-bosses)
5. [Mapas](#5-mapas)
6. [Modos de jogo](#6-modos-de-jogo)
7. [Meta-progressão](#7-meta-progressão)
8. [Sugestões estratégicas](#8-sugestões-estratégicas)

---

## 1. Torres

Todas as torres possuem **3 níveis de upgrade** (Nv.0 → Nv.3).  
Sinergias ativam quando duas torres de elementos compatíveis estão a **menos de 95px** uma da outra.

### 🔥 Brasa (`ember`) — Fogo

| Stat base | Valor |
|-----------|-------|
| Custo | 60💰 |
| Alcance | 110 |
| Dano | 14 |
| Cadência | 0.7s |
| Função | Dano direto + **queimadura (DoT)** |

**Upgrades:**

| Nv. | Custo | Bônus |
|-----|-------|-------|
| 1 | 45💰 | +8 dmg, +10 range |
| 2 | 80💰 | +12 dmg, +15 range, burn 1.2/s |
| 3 | 130💰 | +18 dmg, +20 range, burn 2/s |

**Papel estratégico:** DPS sustentado; excelente contra alvos de HP médio. Combina com veneno (sinergia Chama Tóxica).

**Fraquezas:** Alcance médio; swarm rápido pode vazar antes do DoT acumular.

---

### ❄️ Gelo (`frost`) — Gelo

| Stat base | Valor |
|-----------|-------|
| Custo | 70💰 |
| Alcance | 100 |
| Dano | 10 |
| Cadência | 0.85s |
| Função | **Slow 45%** nos inimigos atingidos |

**Upgrades:**

| Nv. | Custo | Bônus |
|-----|-------|-------|
| 1 | 50💰 | +5 dmg, +10 range, +10% slow |
| 2 | 85💰 | +8 dmg, +15 range, +12% slow |
| 3 | 140💰 | +12 dmg, +22 range, +15% slow |

**Papel estratégico:** Controle de corredor; sinergia com raio (Choque Congelado) e fogo (Vapor Mortal).

**Fraquezas:** Dano baixo sozinho; ineficaz contra boss Fase III (imune a slow).

---

### ⚡ Raio (`storm`) — Raio

| Stat base | Valor |
|-----------|-------|
| Custo | 95💰 |
| Alcance | 130 |
| Dano | 18 |
| Cadência | 1.1s |
| Função | **Corrente elétrica** — salta para até 2 alvos extras (75% dmg por salto) |

**Upgrades:**

| Nv. | Custo | Bônus |
|-----|-------|-------|
| 1 | 65💰 | +10 dmg, +1 salto |
| 2 | 100💰 | +14 dmg, +1 salto |
| 3 | 160💰 | +20 dmg, +2 saltos, +15 range |

**Papel estratégico:** DPS em grupos; burst contra clusters de swarm. Sinergias com gelo e arcano.

**Fraquezas:** Caro cedo; single-target fraco vs brute/warden.

---

### ☠️ Veneno (`venom`) — Veneno

| Stat base | Valor |
|-----------|-------|
| Custo | 75💰 |
| Alcance | 95 |
| Dano | 8 |
| Cadência | 0.55s |
| Função | **DoT veneno 3/s** |

**Upgrades:**

| Nv. | Custo | Bônus |
|-----|-------|-------|
| 1 | 55💰 | +4 dmg, poison +2/s |
| 2 | 90💰 | +7 dmg, poison +3/s |
| 3 | 145💰 | +11 dmg, poison +4/s |

**Papel estratégico:** Dano ao longo do tempo; quebra escudos lentamente. Sinergia com fogo.

**Fraquezas:** Alcance curto; inimigos rápidos passam antes do DoT matar.

---

### 🎯 Atirador (`sniper`) — Físico

| Stat base | Valor |
|-----------|-------|
| Custo | 110💰 |
| Alcance | 220 |
| Dano | 55 |
| Cadência | 2.2s |
| Função | **Alto dano single-target**, longo alcance |

**Upgrades:**

| Nv. | Custo | Bônus |
|-----|-------|-------|
| 1 | 70💰 | +25 dmg, +20 range |
| 2 | 110💰 | +35 dmg, +30 range |
| 3 | 180💰 | +55 dmg, +40 range, pierce +1 (ignora parte da armadura) |

**Papel estratégico:** Eliminar prioritários (cultista, bomber, phantom revelado); boss killer tardio.

**Fraquezas:** Cadência lenta; fraco vs swarm; stealth reduz dano em 65% até revelar.

---

### 💣 Morteiro (`mortar`) — Físico

| Stat base | Valor |
|-----------|-------|
| Custo | 120💰 |
| Alcance | 150 |
| Dano | 28 |
| Cadência | 1.6s |
| Função | **Splash 65px** — dano em área |

**Upgrades:**

| Nv. | Custo | Bônus |
|-----|-------|-------|
| 1 | 75💰 | +12 dmg, splash +10 |
| 2 | 120💰 | +18 dmg, splash +15 |
| 3 | 190💰 | +28 dmg, splash +25 |

**Papel estratégico:** Limpar enxames; DPS em grupos; summons do boss (Fase I).

**Fraquezas:** Overkill em single-target; posicionamento crítico no path curvo.

---

### 🔮 Arcano (`arcane`) — Arcano

| Stat base | Valor |
|-----------|-------|
| Custo | 100💰 |
| Alcance | 115 |
| Dano | 22 |
| Cadência | 0.95s |
| Função | **Ignora 50% da armadura** |

**Upgrades:**

| Nv. | Custo | Bônus |
|-----|-------|-------|
| 1 | 60💰 | +12 dmg, pierce +10% |
| 2 | 100💰 | +16 dmg, pierce +15% |
| 3 | 165💰 | +24 dmg, pierce +25% |

**Papel estratégico:** Counter de cavaleiro e boss com armadura; quebra escudo abissal (Fase II).

**Fraquezas:** Sem efeito de controle; DPS médio vs alvos sem armadura.

---

### 🗿 Obelisco (`obelisk`) — Suporte

| Stat base | Valor |
|-----------|-------|
| Custo | 90💰 |
| Alcance buff | 90 (+12/18/25 por upgrade) |
| Dano | 0 |
| Função | **Buff +18%** no dano de torres próximas (dentro do alcance do obelisco) |

**Upgrades:**

| Nv. | Custo | Bônus |
|-----|-------|-------|
| 1 | 55💰 | buff +6%, range +12 |
| 2 | 90💰 | buff +8%, range +18 |
| 3 | 150💰 | buff +12%, range +25 |

**Papel estratégico:** Multiplicador de build; essencial em setups de sinergia. Não ativa sinergias elementais (elemento suporte).

**Fraquezas:** Não causa dano; ocupa slot sem contribuição direta se mal posicionado.

---

## 2. Sinergias

| Nome | Elementos | Bônus | Como ativar |
|------|-----------|-------|-------------|
| **Chama Tóxica** | 🔥 Fogo + ☠️ Veneno | +25% dano | Torres de fogo e veneno a <95px |
| **Choque Congelado** | ❄️ Gelo + ⚡ Raio | +30% dano | Torres de gelo e raio a <95px |
| **Tempestade Arcana** | 🔮 Arcano + ⚡ Raio | +20% dano | Torres de arcano e raio a <95px |
| **Vapor Mortal** | 🔥 Fogo + ❄️ Gelo | +15% dano | Torres de fogo e gelo a <95px |

**Notas de design:**
- Sinergias empilham com buff do Obelisco.
- Fogo+veneno também tem bônus implícito em combate: inimigo com poison recebe +25% dano de fogo.
- Gelo+raio: inimigo com slow recebe +30% dano de raio.

---

## 3. Inimigos

Escala de HP/velocidade: `1 + stage×0.04 + wave×0.05` (campanha) ou `1 + endlessWave×0.06 + wave×0.04` (endless).

### Tabela resumo

| ID | Nome | HP | Vel. | Ouro | Vidas | Mecânica |
|----|------|-----|------|------|-------|----------|
| `shade` | Sombra 👤 | 28 | 1.1 | 4 | 1 | Básico — filler |
| `runner` | Corredor 💨 | 16 | 2.2 | 3 | 1 | Rápido — testa DPS |
| `brute` | Bruto 💪 | 90 | 0.55 | 9 | 2 | Tank — 2 vidas ao vazar |
| `wyrm` | Serpe 🐉 | 22 | 1.8 | 5 | 1 | **Voa** (-18px no path) |
| `cultist` | Cultista 🧙 | 30 | 0.9 | 6 | 1 | **Cura** aliados próximos (+10 HP a cada 2s, raio 80) |
| `knight` | Cavaleiro 🛡️ | 55 | 0.75 | 7 | 1 | **Armadura 45%** |
| `phantom` | Fantasma 👻 | 24 | 1.4 | 6 | 1 | **Stealth** — 65% menos dano até primeiro hit |
| `bomber` | Bombardeiro 💥 | 35 | 1.0 | 8 | 1 | **Explode** ao morrer (efeito visual) |
| `swarm` | Enxame 🐝 | 8 | 2.5 | 1 | 1 | Fraco e numeroso |
| `splitter` | Divisor ✂️ | 40 | 1.0 | 7 | 1 | **Divide** em 2 swarms ao morrer |
| `warden` | Guardião 🔰 | 70 | 0.65 | 8 | 2 | **Escudo** (30% do HP inicial) + 2 vidas |
| `regen` | Regenerador 💚 | 38 | 1.0 | 6 | 1 | **Regen 4 HP/s** |
| `mirror` | Espelho 🪞 | 45 | 1.0 | 9 | 1 | **Reflete 20%** — debuff cadência na torre atacante |
| `parasite` | Parasita 🦠 | 32 | 1.2 | 7 | 1 | **Debuff ROF** — -30% cadência por 5s na torre killer |
| `mini_golem` | Golem Abissal 🗿 | 420 | 0.48 | 38 | 2 | Mini-boss — armadura 25% |
| `mini_wraith` | Espectro Maior 💀 | 260 | 1.15 | 30 | 1 | Mini-boss — stealth + regen |
| `mini_hydra` | Hidra Menor 🐍 | 340 | 0.65 | 34 | 2 | Mini-boss — divide em enxames |
| `mini_knight` | Cavaleiro Sombrio ⚔️ | 380 | 0.60 | 36 | 2 | Mini-boss — armadura + escudo |

---

### Detalhes por inimigo

#### 👤 Sombra (`shade`)
- **Função:** Inimigo padrão, presente em todas as pools.
- **Fraquezas:** Qualquer torre.
- **Forças:** Nenhuma especial — volume.

#### 💨 Corredor (`runner`)
- **Função:** Pressiona velocidade de resposta do jogador.
- **Fraquezas:** Gelo, veneno pré-colocado, morteiro.
- **Forças:** HP baixo mas velocidade alta — vaza se DPS insuficiente.

#### 💪 Bruto (`brute`)
- **Função:** Wall de HP; puni severamente vazamentos (2 vidas).
- **Fraquezas:** Arcano, sniper, DoT prolongado.
- **Forças:** Absorve burst; lento mas inevitável sem focus fire.

#### 🐉 Serpe (`wyrm`) — Voador
- **Função:** Ignora colisão de chão; path visual elevado.
- **Fraquezas:** Torres com bom alcance no path aéreo; splash.
- **Forças:** Pode surpreender builds focadas só em curvas baixas.

#### 🧙 Cultista (`cultist`) — Curador
- **Função:** Sustain de grupo; prioridade de foco.
- **Fraquezas:** Sniper, burst antes de curar; isolamento.
- **Forças:** Waves com brute/warden ficam muito mais longas.

#### 🛡️ Cavaleiro (`knight`) — Armado
- **Função:** Reduz 45% de todo dano físico/elemental sem pierce.
- **Fraquezas:** Arcano, sniper T3 (pierce), veneno/fogo (DoT ignora parcialmente).
- **Forças:** Resistente a torres sem armor pierce.

#### 👻 Fantasma (`phantom`) — Stealth
- **Função:** Invisível até primeiro dano (recebe só 35% do dano).
- **Fraquezas:** Splash, morteiro, veneno em área, corrente elétrica.
- **Forças:** Engana torres single-target; revelação exige hit inicial.

#### 💥 Bombardeiro (`bomber`)
- **Função:** Ameaça psicológica; explode visualmente ao morrer.
- **Fraquezas:** Eliminar antes de avançar muito (sniper/morteiro).
- **Forças:** HP médio; misturado em waves densas causa caos.

#### 🐝 Enxame (`swarm`)
- **Função:** Flood — adicionado extra em waves >2 (até 4 por wave).
- **Fraquezas:** Splash, corrente, veneno em área.
- **Forças:** Volume puro; consome cadência de torres lentas.

#### ✂️ Divisor (`splitter`)
- **Função:** 1 vira 2 swarms na posição atual do path.
- **Fraquezas:** Overkill com splash no momento da morte.
- **Forças:** Dobra pressão se matado tarde no corredor.

#### 🔰 Guardião (`warden`) — Escudado
- **Função:** Escudo inicial (30% max HP) + 2 vidas ao vazar.
- **Fraquezas:** DPS sustentado, arcano, veneno para drenar escudo.
- **Forças:** Dupla camada (escudo + HP + 2 vidas) — extremamente punitivo.

#### 💚 Regenerador (`regen`)
- **Função:** Regenera 4 HP/s — anula DPS baixo.
- **Fraquezas:** Burst, focus fire, slow para manter sob fogo.
- **Forças:** Sobrevive entre waves de torres fracas; sinergiza com cultista.

#### 🪞 Espelho (`mirror`) — *v1.2*
- **Função:** Ao receber dano, aplica debuff de cadência na torre atacante (2.5s, -25% ROF) + atraso de 0.35s no CD.
- **Fraquezas:** Splash, corrente, múltiplas torres alternando alvo.
- **Forças:** Pune sniper spam e focus fire único; entra no pool Endless wave 12+.
- **Counter:** Morteiro, raio em cadeia, diversificar posições.

#### 🦠 Parasita (`parasite`) — *v1.2*
- **Função:** Ao morrer, reduz cadência da torre que matou em 30% por 5 segundos.
- **Fraquezas:** Morteiro/splash (kill sem torre "owner" clara), múltiplos killers.
- **Forças:** Desorganiza DPS em waves densas do Endless; entra no pool wave 18+.
- **Counter:** Não usar mesma torre para limpar parasitas em sequência.

---

## 4. Bosses e Mini-Bosses

### Regra geral (v1.2.1 — Campanha + Endless)

| Condição | O que spawna |
|----------|--------------|
| **Wave ≥ 5** | **1 Mini-Boss** por wave (rotação entre 4 tipos) |
| **Wave múltipla de 5** (5, 10, 15, 20…) | **1 Mini-Boss + 1 Boss** (Senhor do Abismo) |
| **Wave 20+** (boss) | Boss com **mutador**: 4 sombras/fase em vez de 2 |

**Rotação de Mini-Bosses** (wave 5 → Golem, 6 → Espectro, 7 → Hidra, 8 → Cavaleiro, 9 → Golem…):

| Wave mod 4 | Mini-Boss |
|------------|-----------|
| 0 | 🗿 Golem Abissal |
| 1 | 💀 Espectro Maior |
| 2 | 🐍 Hidra Menor |
| 3 | ⚔️ Cavaleiro Sombrio |

**Campanha Fase 12:** wave 15 = mini-boss + boss final épico (sem duplicar — boss final usa escala de campanha).

**Barra de vida:** Mostra o boss principal em campo; se só houver mini-boss, mostra o mini-boss.

---

### Mini-Bosses (v1.2.1)

#### 🗿 Golem Abissal (`mini_golem`)

| Stat | Valor |
|------|-------|
| HP base | 420 |
| Velocidade | 0.48 |
| Ouro | 38 |
| Vidas ao vazar | 2 |
| Mecânica | **Armadura 25%** |

**Papel:** Tank de mini-boss — absorve DPS, pune vazamento (2 vidas).

---

#### 💀 Espectro Maior (`mini_wraith`)

| Stat | Valor |
|------|-------|
| HP base | 260 |
| Velocidade | 1.15 |
| Ouro | 30 |
| Vidas ao vazar | 1 |
| Mecânica | **Stealth** + **Regen 3 HP/s** |

**Papel:** Alvo traiçoeiro — revela tarde e se cura sob fogo fraco.

---

#### 🐍 Hidra Menor (`mini_hydra`)

| Stat | Valor |
|------|-------|
| HP base | 340 |
| Velocidade | 0.65 |
| Ouro | 34 |
| Vidas ao vazar | 2 |
| Mecânica | **Divide** em 2 enxames ao morrer |

**Papel:** Pressão em dupla camada — matar tarde gera flood.

---

#### ⚔️ Cavaleiro Sombrio (`mini_knight`)

| Stat | Valor |
|------|-------|
| HP base | 380 |
| Velocidade | 0.60 |
| Ouro | 36 |
| Vidas ao vazar | 2 |
| Mecânica | **Armadura 35%** + **Escudo 28% HP** |

**Papel:** Mini-boss mais defensivo — exige arcano/veneno ou DPS sustentado.

**Escala HP mini-boss:** `(0.34 endless / 0.42 campanha) + wave×0.016 + bônus de escala da wave`.

---

### 👹 Senhor do Abismo (`boss`) — Boss Principal

| Stat | Valor |
|------|-------|
| HP base | 2200 (× escala de wave) |
| Velocidade base | 0.45 |
| Ouro | 120 |
| Vidas ao vazar | **5** |
| Escala | `0.72 + floor(wave/5)×0.11` (endless) · `0.88 + tier×0.11` (campanha) |

**Ocorrência:**
- **A cada 5 waves** (5, 10, 15, 20…) em Campanha e Endless.
- Campanha Fase 12: boss final na wave 15 (escala ×1.2 adicional).

---

### Fases do Senhor do Abismo

#### Fase I — Despertar (100% → 70% HP)

| Mecânica | Detalhe |
|----------|---------|
| Invocação | A cada **15s**, spawna **2 Sombras** |
| Telegraph | 2s de aviso visual antes de transição |
| Contra-jogo | Morteiro/splash para summons; DPS no boss |

#### Fase II — Escudo Abissal (70% → 35% HP)

| Mecânica | Detalhe |
|----------|---------|
| Escudo | Ganha escudo = **40% do HP máximo** |
| Velocidade | Reduz para **85%** da velocidade base |
| Regeneração escudo | Se escudo < 15% max HP, regen **2%/s** até 30% max HP |
| Contra-jogo | Arcano, veneno, DPS sustentado no escudo |

#### Fase III — Fúria (35% → 0% HP)

| Mecânica | Detalhe |
|----------|---------|
| Velocidade | **+55%** (×1.55) |
| Imunidade | **Imune a slow** |
| Armadura | +25% redução de dano |
| Visual | Anel pulsante vermelho |
| Contra-jogo | Burst (raio T3, sniper, morteiro); gelo inútil |

**UI do boss:** Barra fixa no topo do canvas com nome, HP% e fase atual. Banner + screen shake nas transições.

---

## 5. Mapas

| # | ID | Nome | Cor tema | Característica |
|---|-----|------|----------|----------------|
| 0 | `void` | Vazio Profundo | Índigo | Path em Z longo; 12 spots sugeridos |
| 1 | `spiral` | Espiral Abissal | Teal | Path em espiral vertical; 13 spots |
| 2 | `crypt` | Criptas Sombrias | Magenta | Path em S horizontal; 13 spots |

**Posicionamento (v1.1+):** Torres podem ser colocadas em **qualquer posição válida** (livre), não apenas nos spots. Validação: fora do path (40px), sem sobreposição (44px entre torres), dentro das bordas do mapa.

---

## 6. Modos de jogo

### Campanha
- **12 fases** com pools de inimigos crescentes.
- Ouro/vidas/recompensa de Essência por fase.
- Fase 12: 15 waves + boss final.

### Endless 2.0 (v1.2 — implementado)

| Aspecto | Comportamento |
|---------|---------------|
| Seleção de mapa | Jogador escolhe 1 dos 3 mapas no lobby |
| Troca de mapa | **Nunca** — mesma arena até derrota |
| Torres | **Persistem** — build evolui com upgrades |
| Quantidade | `floor(10 × 1.08^wave)`, cap 70 inimigos/wave |
| HP inimigos | `1 + wave×0.06 + floor(wave/10)×0.15` |
| Velocidade | `1 + min(wave×0.02, 0.8)` |
| Spawn rate | `max(0.25s, base × 0.97^wave)` |
| Ouro/kill | Base + `floor(wave/5)` |
| Ouro/wave clear | `12 + wave×4 + floor(wave/5)×5` |
| Mini-Boss | **Toda wave ≥ 5** (1 por wave, rotação) |
| Boss | **Toda wave múltipla de 5** (5, 10, 15…) |
| Mutador boss | Wave **20+** — 4 sombras/fase |
| Elite | A cada 5 waves — ameaças extras no pool |
| **Auto Wave** | Botão `⚡ Auto: ON/OFF` — próxima wave em 2.2s após clear |
| Pool | 12 base → +Espelho wave 12 → +Parasita wave 18 |
| Recorde | `endlessBestByMap` por mapa (void/spiral/crypt) |

#### Marcos de recompensa

| Wave | Bônus |
|------|-------|
| 10 | +50 ouro |
| 15 | +1 vida |
| 20 | +5 Essência ao fim da run |
| 25 | 1 venda com reembolso 100% |

#### Exemplos de composição por wave

| Wave | Mini-Boss | Boss |
|------|-----------|------|
| 4 | — | — |
| 5 | Golem Abissal | 👹 Senhor do Abismo |
| 6 | Espectro Maior | — |
| 7 | Hidra Menor | — |
| 8 | Cavaleiro Sombrio | — |
| 9 | Golem Abissal | — |
| 10 | Espectro Maior | 👹 Senhor do Abismo |
| 15 | (rotação) | 👹 Senhor do Abismo |
| 20 | (rotação) | 👹 + mutador (4 sombras) |

---

## 7. Meta-progressão

| Upgrade | Efeito | Max | Custo/nível |
|---------|--------|-----|-------------|
| 💰 Ouro+ | +15 ouro inicial | 6 | 4✨ |
| ❤️ Vida+ | +1 vida inicial | 5 | 5✨ |
| ⚔️ Dano | +4% dano torres | 10 | 3✨ |
| ✨ Essência+ | +12% essência ganha | 8 | 4✨ |
| 💎 Venda+ | +5% ao vender | 5 | 3✨ |
| 📈 Juros | +3 ouro por wave | 6 | 5✨ |

Essência ganha em toda run (vitória ×1.5, derrota ×0.6).

---

## 8. Sugestões estratégicas

### 8.1 Endless 2.0 — ✅ Implementado (v1.2)

Ver seção **Modos de jogo → Endless 2.0** acima para fórmulas e tabelas completas.

**Próximas melhorias sugeridas (v1.3):**
- Escolha no marco 15: vida vs upgrade T1 grátis
- Mutação de mapa opcional (benéfica ou mista) escolhida no lobby
- Conquistas por mapa (`Endless 20 — Vazio`, etc.)

---

### 8.2 Novos inimigos sugeridos

| Nome | Mecânica | Por que adicionar |
|------|----------|-------------------|
| **Espelho** | ✅ v1.2 — Reflete debuff de cadência na torre atacante | Pune sniper spam |
| **Parasita** | ✅ v1.2 — Ao morrer: -30% ROF da torre killer 5s | Força rotação de alvos |
| **Profeta** | Aura: +15% vel e +10% armadura em raio 100 | Alvo prioritário em waves tardias |
| **Rift** | Teleporta 80px adiante no path ao atingir 50% HP | Quebra setups estáticos |
| **Leech** | Rouba 5 ouro do jogador ao vazar | Punição econômica sem ser injusta |

---

### 8.3 Novos bosses sugeridos

| Boss | Fantasia | Fases | Onde usar |
|------|----------|-------|-----------|
| **Arqui-Sombra** | Clone das torres do jogador | I: copia 1 torre / II: invisível / III: explode clones | Endless wave 16+ |
| **Hidra Abissal** | Multi-cabeça regenerativa | Cabeças cortadas viram swarms | Endless wave 24+ |
| **O Vazio** | Inimigo que absorve projéteis | Janelas de vulnerabilidade a cada 8s | Campanha DLC / wave 40 endless |

---

### 8.4 Manter estratégia em waves longas

1. **Cap de densidade visual** — acima de 60 inimigos simultâneos, aumentar HP em vez de quantidade.
2. **Elite modifiers** — a cada 5 waves, 1 mutador leve (ex: "Esta wave: +2 phantoms garantidos").
3. **Decision windows** — entre waves 15+, oferecer escolha: +ouro OU +1 upgrade grátis OU reparar 3 vidas.
4. **Sinergia obrigatória tardia** — waves 25+ com knights + wardens + cultists exigem composição elemental, não só DPS bruto.
5. **Leaderboard local** — `endlessBest` por mapa (3 entradas), não global único.
6. **Respec limitado** — 1 venda grátis a cada 10 waves no endless para adaptar sem resetar mapa.

---

*Documento criado em junho/2026 — Abyssal Defense · Arcade Hub*