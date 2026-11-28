# GameDev Tutor

Uma Agent Skill educacional para montar cursos de desenvolvimento de jogos sob medida, estudar com tutoria de IA e continuar o mesmo curso no Codex, Claude Code e Antigravity. Não é um servidor MCP e não executa código por si só.

## Instalação

Após publicar a pasta `skills/gamedev-tutor/` na branch `main` do repositório, use o [Skills CLI](https://github.com/vercel-labs/skills) (Node.js 22.20+ segundo a documentação consultada em 28/11/2026):

```bash
npx skills add rafaelcoelhox/awesome-ai-gamedev --skill gamedev-tutor -a codex -a claude-code -a antigravity -a antigravity-cli -g
```

Para instalar somente em um agente, mantenha apenas o `-a` correspondente (`codex`, `claude-code`, `antigravity`, `antigravity-cli`). Retire `-g` para instalação no projeto. Confira as opções com `npx skills --help`. O instalador é de terceiros; instalação manual abaixo dispensa Node.js e npm.

### Instalação manual a partir deste ZIP

Extraia e copie o diretório inteiro `gamedev-tutor` (não apenas SKILL.md) para os caminhos desejados:

| Cliente | Global | Projeto |
|---|---|---|
| Codex | `~/.agents/skills/` | `.agents/skills/` |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| Antigravity App, IDE, CLI | `~/.gemini/config/skills/` | `.agents/skills/` |

No Linux/macOS, a partir do diretório que contém `gamedev-tutor/`, para uma primeira instalação global (se o destino já existir, faça backup e revise a atualização antes):

```bash
for dest in "$HOME/.agents/skills" "$HOME/.claude/skills" "$HOME/.gemini/config/skills"; do
  mkdir -p "$dest"
  if [ ! -e "$dest/gamedev-tutor" ] && [ ! -L "$dest/gamedev-tutor" ]; then
    cp -R gamedev-tutor "$dest/"
  else
    printf 'Já existe: %s/gamedev-tutor
' "$dest"
  fi
done
```

No Windows, use os mesmos caminhos relativos à pasta do usuário e copie a pasta inteira pelo explorador. Reinicie a sessão do agente se necessário. No agy, `/skills reload` também recarrega skills conforme a documentação. No Claude Code ou Antigravity, tente `/gamedev-tutor`; no Codex, selecione a Skill no menu de skills ou peça explicitamente pelo nome. Em qualquer cliente, uma solicitação natural pode ativá-la, dependendo da descoberta do cliente.

Para instalações via CLI, `npx skills list -g`, `npx skills check`, `npx skills update gamedev-tutor` e `npx skills remove gamedev-tutor -g` são comandos de gerenciamento; confira o escopo na versão instalada. Para instalação manual, atualize ou remova apenas a pasta específica em cada destino. Não remova o diretório de estudo do aluno.

## Exemplos de uso

- Use gamedev-tutor e monte um curso de Godot para mim. Tenho 1 hora por dia e nunca programei.
- Quero estudar apenas arte 3D e animação com ferramentas open source, em português, sem seguir a trilha padrão.
- Monte um curso de oito semanas de Unreal para um programador C++. Quero poder editar o currículo antes de começar.
- Ensine a próxima aula e faça perguntas de revisão, sem mostrar as respostas ainda.
- Revise meu código e me dê pistas, não a solução.
- Salve meu curso neste workspace. Vou continuar no Antigravity amanhã.
- Retome o curso deste diretório e verifique o que ainda preciso aprender.

## Dados, recência e privacidade

O tutor consulta o catálogo público e as fontes originais conforme as permissões de rede do cliente. Fora do repositório, não precisa de clone. O snapshot incluído serve de fallback; sua data não comprova a atualização das referências. Não presume acesso a vídeos ou artigos que não conseguiu abrir. O aluno pode salvar perfil, curso e progresso localmente, mediante autorização, e abrir o mesmo diretório em outro agente. Nenhuma infraestrutura, token adicional ou assinatura de curso é exigida; o acesso ao próprio cliente de IA pode ter custos. Não há servidor, telemetria própria ou processo em segundo plano.

## Documentação e limites da validação

- [Agent Skills](https://agentskills.io/specification)
- [Codex skills](https://developers.openai.com/codex/skills)
- [Claude Code](https://code.claude.com/docs/en/skills)
- [Antigravity](https://antigravity.google/docs/skills)
- [Skills CLI e agentes suportados](https://github.com/vercel-labs/skills/blob/main/src/agents.ts)

Formato e diretórios revisados documentalmente em 28/11/2026. Os clientes não foram executados neste ambiente. Veja VALIDATION.md. O comando remoto só encontrará a Skill depois da publicação; a instalação manual funciona a partir dos arquivos entregues, sujeita ao suporte do cliente.

Licença: [LICENSE.md](LICENSE.md).
