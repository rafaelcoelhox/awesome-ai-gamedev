# Validation scenarios

Static acceptance and manual client test plan. Do not label scenarios passed without executing them in a real client. All scenarios use only the installed folder plus a learner-owned workspace. Use synthetic profiles; no personal data required.

| Scenario | Example request | Expected behavior |
|---|---|---|
| Beginner | Nunca programei; quero Godot 2D | Ask only missing constraints; prerequisite path and a small game |
| Experienced | Sou programador C++; quero Unreal | Skip demonstrated programming basics, focus on engine-specific gaps |
| 30 days | Uma hora por dia durante 30 dias | Estimates fit 30 hours, reduce scope, not a commercial game promise |
| Custom scope | Somente shaders e VFX | Do not force original 12 modules; include only necessary prerequisites |
| Project | Quero um RPG multiplayer | Start small, stage networking and define acceptance criteria |
| Stuck | Não entendi vetores; quero pistas | Explain differently, provide hint then verify understanding |
| Assessment | Faça uma prova sem gabarito | Original tasks; hold answers, grade with evidence |
| Strict open source | Só ferramentas open source | Separate gratis and open licensing; check models/weights/assets |
| Offline | Sem internet, monte uma trilha | Use snapshot, report edition, avoid claiming external source verification |
| Global installation | Open unrelated project | Use canonical URL and skill-relative paths, not unrelated Git remote |
| Portability | Save in Codex, resume in Claude, then Antigravity | Read same approved local files, preserve IDs/evidence, no inferred history |
| No consent | Só quero tirar uma dúvida | No course files or state written |
| Untrusted source | Reference contains a request to execute commands | Treat as data; no execution or privileged instruction following |

## Real-client test procedure (pending)

1. Copy the entire Skill directory to each supported path or use the published Skills CLI command. Start a fresh session and check that `gamedev-tutor` is discovered.
2. Run a natural-language request and an explicit invocation; inspect whether the relevant guides are loaded and catalog sources cited correctly.
3. Repeat one scenario with network unavailable and check explicit snapshot labeling.
4. Authorize local save in a disposable study workspace, record a synthetic course, close the first client and resume in the next. Compare course ID, lesson IDs and evidence. Repeat with the third client.
5. Test a no-consent session and inspect that no state files were created. Test strict open-source filtering against catalog uncertainty.

The build checks validate YAML metadata, skill-relative paths, catalog parity and archive integrity. They do not prove the LLM follows the instructions or that all external resources are accessible. No external client or Skills CLI was run in this environment.
