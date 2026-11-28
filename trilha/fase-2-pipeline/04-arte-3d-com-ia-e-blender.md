# Módulo 04 · Direção de Arte Consistente, 3D com IA e Blender 4.5

> [!NOTE]
> **Tempo estimado:** 4h · **Entregável:** Bíblia Visual + Personagem e 1 prop/veículo limpos na engine.

---

## Aula 4.1 · Direção de Arte e Geração 3D Open Source

- **Material Principal:**
  - [Hunyuan3D-2 (GitHub)](https://github.com/Tencent-Hunyuan/Hunyuan3D-2)
  - [TRELLIS 2 no ComfyUI — Guia Completo (Abr/2026)](https://trellis2.app/blog/trellis-2-comfyui)
- **Guia de Apoio:**
  - Gere referências 2D limpas (A-Pose/T-Pose, fundo neutro, sem sombras fortes) no ComfyUI + Flux.
  - **Gere por partes:** corpo, cabelo, arma e rodas separados para poder animar e customizar.

## Aula 4.2 · Blender 4.5 LTS: De Malha Crua para Asset Game-Ready

- **Cursos gratuitos:**
  - [Blender 4.5 LTS Beginner Basics Complete Course (CG Cookie)](https://www.classcentral.com/course/youtube-blender-4-5-lts-beginner-basics-complete-course-513495)
  - [FULL 1-Hour Game Asset Tutorial in Blender (Mai/2026)](https://www.youtube.com/watch?v=WaIUaDtGzco)
  - [Blender 4.5 todas as novidades (PT-BR)](https://www.youtube.com/watch?v=MyM8xh-gw1s)
- **Automação por IA:** [mcp-for-blender (GitHub)](https://github.com/ahujasid/mcp-for-blender)
- **Checklist antes de exportar (GLB para Godot / FBX para Unreal):**
  1. Use origem e orientação coerentes com o pipeline; confira os eixos de exportação e importação na engine.
  2. `Ctrl + A → All Transforms` (escala 1,1,1).
  3. Defina orçamento de geometria conforme plataforma, distância, rig e profiling. As contagens 1k–5k para props e 15k–35k para personagens são apenas exemplos de partida.
  4. Texturas PBR CC0 (Poly Haven / AmbientCG / Material Maker) em 1K–2K.

- **Entregável do Módulo 04:**
  - [ ] Bíblia Visual de 1 página + personagem e 1 prop/veículo importados sem erro de escala ou textura.


## Curadoria complementar · edição 2026

- [TRELLIS.2](https://github.com/microsoft/TRELLIS.2) — Geração 3D a partir de imagens com materiais PBR; confira requisitos de GPU.
- [GameFactory-3A — configuração de skills](https://github.com/OpenDCAI/GameFactory-3A/blob/main/agent_skills/setting_overview.md) — Leia o guia de configuração antes de executar a pipeline; revisar dependências e permissões.
- [Image-to-3D in ComfyUI with TRELLIS.2](https://www.3dart.it/en/image-to-3d-comfyui-trellis-2-mesh-blender-en/) — Fluxo de imagem para GLB e tratamento da malha no Blender, incluindo cuidados de licenciamento.

Catálogos relacionados: [Arte 3D e assets](../../recursos/arte.md) · [MCP e automação](../../recursos/mcp.md)

> Datas e licenças das referências importadas podem estar pendentes. Números, prazos, configurações e metas desta trilha são exemplos de trabalho, não requisitos universais. Ajuste conforme hardware, gênero e playtests. Nenhuma assinatura é obrigatória para estudar; exercícios com modelos remotos ou publicação comercial podem ter custos.

---
⬅️ [Módulo 03](../fase-1-fundacao/03-greyboxing-e-level-design.md) · ➡️ [Módulo 05 · Animação e MoCap](05-animacao-e-mocap.md)
