# Módulo 03 · Prototipagem Rápida (Greyboxing) e Level Design

> [!NOTE]
> **Tempo estimado:** 3–4h · **Entregável:** Fase 100% jogável em blocos cinzas (`v0.1-greybox`).

---

## Aula 3.1 · Greyboxing (Blockout) e Métricas

- **Material Principal:** [The Level Design Book](https://book.leveldesignbook.com/) *(seções Blockout, Metrics, Sightlines e Pacing)*
- **Guia de Apoio:**
  - Defina altura do personagem (~1.8m), altura de pulo e largura de corredor antes de construir.
  - Use **CSG Nodes / TrenchBroom** (Godot) ou **Modeling Tools** (`Shift + 5`, Unreal) com apenas 3 cores sólidas (cinza = chão/parede, laranja = interativo, vermelho = perigo).
  - Teste reduzir arenas vazias e compare o ritmo em playtests.

## Aula 3.2 · Implementando 3Cs e Mecânica Central com Agentes

- Parta do *Starter Template* da engine e peça ao agente para expor velocidade, pulo e cooldown no Inspector (`@export` / `UPROPERTY`).
- **Entregável do Módulo 03 (Fim da Fase 1):**
  - [ ] Mini-fase de 2–3 minutos em blocos cinzas com início, desafio e fim.
  - [ ] Movimentação + 1 mecânica central jogáveis e tag `v0.1-greybox` no Git.


## Curadoria complementar · edição 2026

- [Primeiro platformer com IA](https://aigamedev.ai/tutorials/double-jump-phaser/) — Construa um jogo web com Phaser; observe como o autor mede e corrige o salto.

Catálogos relacionados: [Game design e level design](../../recursos/design.md) · [Engines e programação](../../recursos/engines.md)

> Datas e licenças das referências importadas podem estar pendentes. Números, prazos, configurações e metas desta trilha são exemplos de trabalho, não requisitos universais. Ajuste conforme hardware, gênero e playtests. Nenhuma assinatura é obrigatória para estudar; exercícios com modelos remotos ou publicação comercial podem ter custos.

---
⬅️ [Módulo 02](02-agentes-git-e-mcp.md) · ➡️ [Módulo 04 · Arte 3D com IA e Blender](../fase-2-pipeline/04-arte-3d-com-ia-e-blender.md)
