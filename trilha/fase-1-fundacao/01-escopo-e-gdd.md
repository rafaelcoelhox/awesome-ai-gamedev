# Módulo 01 · Mentalidade de Estúdio, Escopo e One-Page GDD

> [!NOTE]
> **Tempo estimado:** 2h · **Pré-requisitos:** Nenhum · **Entregável:** Engine instalada + `one-page-gdd.md` auditado.

---

## Aula 1.1 · A Armadilha do "Jogo dos Sonhos" e Escopo Publicável

**Por que importa:** IA acelera código e assets, mas não elimina o custo de integrar e testar sistemas. Um escopo explícito reduz risco de retrabalho; o prazo depende da equipe e do jogo.

- **Material Principal:** [Develop.games — Guia Aberto de Desenvolvimento Indie](https://develop.games/) *(foco em Scope e Design Documents)*
- **Guia de Apoio:**
  - Avance sempre em 3 marcos: **Protótipo 48h** (blocos cinzas + 1 mecânica) → **Vertical Slice** (1 fase curta com cara de jogo pronto) → **MVP Publicável**.
  - **Exercício de corte de escopo (80% como hipótese):** experimente mover até 80% das ideias secundárias para `ideias-futuras.md`.
- **Mão na Massa:**
  - [ ] Escreva em 1 frase o escopo do seu Protótipo 48h.
  - [ ] Crie `ideias-futuras.md` com tudo o que fica fora da primeira versão.

---

## Aula 1.2 · Core Loop e os 3Cs antes dos Gráficos

**Por que importa:** O visual ajuda a comunicar o jogo; core loop e controles responsivos contribuem para a experiência, sem garantir retenção ou evitar reembolsos.

- **Material Principal:** Jogue 2 vencedores recentes da **GMTK Game Jam** e observe como 1 única mecânica sustenta o jogo inteiro.
- **Guia de Apoio:**
  - **Core Loop:** ciclo de 30s repetido centenas de vezes (*Explorar → Agir → Feedback → Recompensa*).
  - **3Cs:** *Character* (velocidade/pulo), *Camera* (1ª/3ª pessoa/top-down) e *Controls* (máximo 4 ações além de andar no começo).
- **Mão na Massa:**
  - [ ] Descreva em 3 linhas o que o jogador faz nos primeiros 30 segundos usando apenas verbos de ação.

---

## Aula 1.3 · One-Page GDD como Cérebro dos Agentes de IA

**Por que importa:** Um GDD curto pode facilitar o alinhamento de contexto. Documentos longos não causam necessariamente alucinações; forneça seções relevantes e valide as respostas.

- **Material Principal:** Template [`templates/one-page-gdd.md`](../../templates/one-page-gdd.md)
- **Prompt de Auditoria de Escopo:**
```text
Atue como um Diretor de Produção Indie rigoroso. Leia meu One-Page GDD abaixo.
1. Aponte os 3 maiores riscos de escopo para um dev solo.
2. Sugira cortes para validar a diversão em 48 horas.
3. Reescreva "Escopo Travado" separando Protótipo 48h, Vertical Slice e O que FICA DE FORA.

[COLE SEU ONE-PAGE GDD AQUI]
```
- **Mão na Massa:**
  - [ ] Preencha `one-page-gdd.md` e aplique os cortes sugeridos pelo prompt acima.

---

## Aula 1.4 · Escolhendo sua Engine sem Dogma

<details open>
<summary><strong>Godot 4.5+ (100% Open Source · Licença MIT)</strong></summary>

- **Cursos gratuitos:** [Learn GDScript From Zero (GDQuest)](https://gdquest.itch.io/learn-godot-gdscript) + [Master 3D in Godot 4.5 (YouTube PT-BR)](https://www.youtube.com/watch?v=yi13lzU6Ueo)
- **Por que escolher:** tamanho e requisitos variam por versão, sem royalties da engine e usa arquivos de texto (`.gd`, `.tscn`) fáceis para LLMs editarem.

</details>

<details>
<summary><strong>Unreal Engine 5.8 (Foco AAA / Realismo)</strong></summary>

- **Cursos gratuitos:** [UE 5.8 Starter Course (YouTube · 2026)](https://www.youtube.com/watch?v=e83pKSlfGR0) + [Learn Unreal Engine 5 Free Complete Course](https://www.youtube.com/watch?v=LyEsOYSj2Is)
- **Por que escolher:** Engine proprietária com condições comerciais específicas; consulte a licença vigente. Lumen/Nanite e GAS são recursos úteis; requisitos de GPU variam com o projeto.

</details>

- **Entregável do Módulo 01:**
  - [ ] Engine instalada e projeto vazio abrindo normalmente.
  - [ ] `one-page-gdd.md` salvo na pasta raiz do projeto.


## Curadoria complementar · edição 2026

- [Godot 4.7](https://godotengine.org/releases/4.7/) — Conheça os recursos da versão antes de escolher a arquitetura.
- [Godot 4.7 — primeiro jogo 2D](https://docs.godotengine.org/en/4.7/getting_started/first_2d_game/index.html) — Percorra o tutorial completo e use a IA para revisão, não para substituir o entendimento.

Catálogos relacionados: [Game design e level design](../../recursos/design.md) · [Engines e programação](../../recursos/engines.md) · [Cursos e tutoriais](../../recursos/cursos.md)

> Datas e licenças das referências importadas podem estar pendentes. Números, prazos, configurações e metas desta trilha são exemplos de trabalho, não requisitos universais. Ajuste conforme hardware, gênero e playtests. Nenhuma assinatura é obrigatória para estudar; exercícios com modelos remotos ou publicação comercial podem ter custos.

---
⬅️ [Voltar ao Início](../../README.md) · ➡️ [Módulo 02 · Agentes, Git e MCP](02-agentes-git-e-mcp.md)
