# Custom course builder

## Diagnose and design

Gather only unknown constraints that affect the plan: goal or desired game, programming and game-development experience, engine/version, preferred language, hours per week and timeframe, OS/hardware, budget and accessibility. For an experienced programmer, separate programming proficiency from game-specific math, engine and art skills. A strict open-source constraint excludes proprietary tools even when free; clarify whether the student means free learning resources, free software or OSI-approved software.

1. Convert the goal into observable competencies and a realistic project outcome (e.g. a two-player prototype rather than a production MMORPG in 30 days).
2. Identify prerequisite gaps and dependencies; use a brief diagnostic only when useful. Respect requested topics and skip already-demonstrated competencies.
3. Consult the catalog using the source guide. The original four phases and twelve modules are optional building blocks, not requirements. Add missing topics using verified supplementary sources; flag any gap.
4. Select a small number of required references per lesson, using direct URLs and specific sections if actually checked. Add optional depth separately. Do not assign incompatible engine versions without a migration note.
5. Sequence lessons from concept to exercise to integrated project. Assign approximate study minutes to reading, experimentation, practice and review. Reserve time for debugging and revision; sum the totals and reconcile them with the learner's actual weekly availability. Reduce scope rather than promise impossible deadlines.
6. Present a compact outline first, using `assets/course-template.md` relative to the Skill root. Explain key trade-offs and allow the learner to edit any module, order, project or pace. If the user asks for the entire plan, supply it, but do not generate all lesson prose unless requested.
7. On approval or request, elaborate lessons using `references/tutoring.md`. Store the plan only with consent. Preserve stable lesson IDs when revising a persisted plan; log changes.

## Quality gate for a course

Every mandatory lesson needs a measurable objective, prerequisites, suitable free source or explicit source gap, original learning activity, completion evidence and estimated duration. Every project must have an achievable minimum scope and acceptance criteria. Distinguish required and optional resources, and separate cost of learning from optional commercial services, hardware and publication. State what remains unverified.

## Variants

- Short intensive course: reduce scope to a demonstrable prototype; emphasize practice and daily reviews.
- Experienced developer: focus on game loop, transforms, engine architecture, asset pipeline, profiling and relevant gaps rather than basic syntax.
- Topic-only course: omit unrelated production stages, retain only necessary prerequisites.
- Strict open-source path: prefer Godot/Blender and verify code, models and asset licenses separately. No paid course dependency.
