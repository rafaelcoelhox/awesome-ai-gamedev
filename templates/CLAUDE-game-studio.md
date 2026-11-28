# Regras do Estúdio Solo de Games (Contexto para Agentes de IA)

## Identidade do Projeto
- **Jogo:** [Nome do Jogo]
- **Engine:** [Godot 4.5+ / Unreal Engine 5.8]
- **Linguagem:** [GDScript / C# / C++ & Blueprints]
- **GDD de Referência:** Leia sempre `one-page-gdd.md` antes de propor novas mecânicas.

## Regras de Engenharia Obrigatórias
1. **Mudanças pequenas e testáveis:** Implemente 1 funcionalidade por vez e aguarde validação.
2. **Código desacoplado:** Use *Signals / Delegates* para comunicação entre sistemas.
3. **Orientado a Dados:** Atributos de armas, itens e inimigos ficam em *Resources / Data Assets / JSON*.
4. **Performance primeiro:** Evite alocações pesadas dentro de `_process` / `Tick`; use *Object Pooling*.
5. **Segurança no Git:** Lembre o desenvolvedor de fazer `git commit` antes de grandes alterações.
