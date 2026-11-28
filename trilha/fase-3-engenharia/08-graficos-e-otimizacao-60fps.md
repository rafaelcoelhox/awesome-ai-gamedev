# Módulo 08 · Gráficos, Profiling e Meta 60 FPS Reais

> [!NOTE]
> **Tempo estimado:** 4h · **Entregável:** Relatório Antes/Depois + Build rodando a 60 FPS (≤ 16.6 ms).

---

## Aula 8.1 · Diagnóstico Real de Gargalos (Sem Chute)

- **Material Principal:**
  - [RenderDoc (GitHub)](https://github.com/baldurk/renderdoc) — Debugger gráfico open source.
  - Unreal: [Mastering Performance Analysis with Unreal Insights (YouTube)](https://www.youtube.com/watch?v=HQLYkwoDoT4) + [Profiling with Purpose (Epic Dev; data a confirmar)](https://dev.epicgames.com/community/learning/tutorials/qEzo/unreal-engine-profiling-with-purpose-performance-lessons-from-a-real-unreal-project).
  - Godot: [How we optimized our 3D Godot game to hit 60 FPS on an Intel HD](https://www.reddit.com/r/godot/comments/1p8v3vd/how_we_optimized_our_3d_godot_game_to_hit_60_fps/).
- **Regra de ouro:** Use o profiler do editor para diagnóstico e valide em **build exportada** no hardware-alvo. Orçamento de 60 FPS ≈ **16,67 ms** por frame; monitore também percentis e picos.

## Aula 8.2 · Otimização Prática e Upscaling Open Source

- **Material Principal:** [AMD FidelityFX SDK / FSR 3.1.6 (GitHub · MIT)](https://github.com/GPUOpen-LibrariesAndSDKs/FidelityFX-SDK)
- **Checklist:** desligue `Cast Shadows` em luzes pequenas, use *Baked Lighting* quando o cenário for estático, ative LODs, use Instancing (`MultiMeshInstance3D` / *HISMC*) e comprima texturas (BC7/ETC2).
- **Entregável do Módulo 08:**
  - [ ] Build exportada estável a 60 FPS em PC intermediário com menu de presets gráficos funcionando.


## Curadoria complementar · edição 2026

- [Godot 4.7 — Performance](https://docs.godotengine.org/en/4.7/tutorials/performance/index.html) — Estude gargalos de CPU/GPU, otimização 3D e compilação de shaders.

Catálogos relacionados: [Performance e gráficos](../../recursos/performance.md)

> Datas e licenças das referências importadas podem estar pendentes. Números, prazos, configurações e metas desta trilha são exemplos de trabalho, não requisitos universais. Ajuste conforme hardware, gênero e playtests. Nenhuma assinatura é obrigatória para estudar; exercícios com modelos remotos ou publicação comercial podem ter custos.

---
⬅️ [Módulo 07](../fase-2-pipeline/07-audio-musica-e-lipsync.md) · ➡️ [Módulo 09 · QA, Playtest e Polimento](09-qa-playtest-e-polimento.md)
