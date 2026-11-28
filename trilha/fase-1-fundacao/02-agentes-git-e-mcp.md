# Módulo 02 · Engenharia, Git/LFS e Agentes via MCP

> [!NOTE]
> **Tempo estimado:** 3h · **Pré-requisitos:** Módulo 01 · **Entregável:** Git + LFS ativos e agente conectado via MCP.

---

## Aula 2.1 · Controle de Versão Blindado (Git + Git LFS)

**Por que importa:** Agentes editam vários arquivos em segundos. Sem *commits* frequentes e Git LFS para binários pesados, um bug pode destruir dias de trabalho.

- **Material Principal:** Git LFS (`git-lfs.com`) + GitHub Desktop + templates [`gitattributes-godot`](../../templates/gitattributes-godot) / [`gitattributes-unreal`](../../templates/gitattributes-unreal).
- **Regra de ouro:** Funcionou na engine? `git commit`. Vai pedir tarefa grande ao agente? `git commit` **antes**.
- **Mão na Massa:**
  - [ ] Inicialize o Git + LFS na pasta do projeto e faça o commit inicial.

---

## Aula 2.2 · Estúdio de Agentes Open Source e Regras de Contexto

- **Cursos gratuitos recomendados:**
  - [AI Agents Course (Hugging Face)](https://huggingface.co/learn/agents-course/unit0/introduction)
  - [Cursos Gratuitos da Anthropic no Coursera](https://blog.coursera.org/10-free-anthropic-ai-courses-launch-today-on-coursera-with-more-coming-each-month-to-help-learners-stay-current/) *(foco em Agent Skills)*
- **Ferramentas Open Source:** **Cline**, **Roo Code** (VS Code) ou **Aider** + template [`templates/CLAUDE-game-studio.md`](../../templates/CLAUDE-game-studio.md).
- **Mão na Massa:**
  - [ ] Instale seu agente open source e use `AGENTS.md` ou o nome de arquivo efetivamente lido pelo cliente escolhido; para Claude Code, adapte o template para `CLAUDE.md`.

---

## Aula 2.3 · Conectando a IA ao Editor via MCP

- **Curso gratuito oficial:** [Model Context Protocol (MCP) Course — Hugging Face + Anthropic](https://huggingface.co/learn/mcp-course/unit0/introduction)

<details open>
<summary><strong>Godot / Multi-Engine</strong></summary>

- [awesome-3d-skills (GitHub)](https://github.com/zhuyansen/awesome-3d-skills)
- [Best MCP Servers for Game Development in 2026 (Sprixen)](https://sprixen.com/blog/best-mcp-servers-for-game-development-2026)

</details>

<details>
<summary><strong>Unreal Engine 5.8</strong></summary>

- [Unreal MCP Setup: Connect Claude to UE 5.8 (Official Plugin) — YouTube (Nov/2026)](https://www.youtube.com/watch?v=uzacQGEZUh0)

</details>

- **Prompt padrão de segurança (Ciclo Prompt → Teste → Commit):**
```text
Leia one-page-gdd.md e o arquivo de regras do projeto.
Quero implementar APENAS: [1 funcionalidade pequena].
1. Explique em 3 tópicos a abordagem desacoplada.
2. Liste os arquivos/nós que serão alterados.
3. Aguarde minha aprovação antes de editar.
```
- **Entregável do Módulo 02:**
  - [ ] Repositório Git + LFS funcionando.
  - [ ] Agente conectado via MCP criando/modificando 1 objeto de teste na cena.


## Curadoria complementar · edição 2026

- [Hugging Face — Context Course](https://github.com/huggingface/context-course) — Fundamentos de context engineering para agentes de código.
- [Claude Code Game Studios](https://github.com/Donchitos/Claude-Code-Game-Studios) — Examine a divisão de responsabilidades, os agentes e as skills de um estúdio virtual. Claude Code pode ter custo.
- [Godot MCP](https://github.com/Coding-Solo/godot-mcp) — Inspecione ferramentas de execução do editor, projetos e captura de logs.
- [Unreal MCP in Unreal Editor](https://dev.epicgames.com/documentation/unreal-engine/unreal-mcp-in-unreal-editor) — Documentação oficial da integração MCP; selecionar a versão correspondente à engine instalada.

Catálogos relacionados: [Agentes, Skills e contexto](../../recursos/agentes.md) · [MCP e automação](../../recursos/mcp.md)

> Datas e licenças das referências importadas podem estar pendentes. Números, prazos, configurações e metas desta trilha são exemplos de trabalho, não requisitos universais. Ajuste conforme hardware, gênero e playtests. Nenhuma assinatura é obrigatória para estudar; exercícios com modelos remotos ou publicação comercial podem ter custos.

---
⬅️ [Módulo 01](01-escopo-e-gdd.md) · ➡️ [Módulo 03 · Greyboxing e Level Design](03-greyboxing-e-level-design.md)
