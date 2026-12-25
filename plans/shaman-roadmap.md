# Shaman Project Roadmap — Quantum Readiness Assessment (Aurora Ledger)

- **Primary Track:** Track A (propuesto, pendiente de aprobación) | **Secondary Track:** contención de alcance tipo Track E; Track B solo si el laboratorio incluye criptografía deliberadamente débil
- **Current Phase:** Phase 0 | **Active Slice:** ninguno
- **Active Build Mode:** pendiente de elección
- **Per-Phase Mode Map:** P0: Collaborative | P1: pendiente | P2: pendiente | P3: pendiente | P4: pendiente

## Phase-Exit Gates

- [ ] **Phase 0 — Investigate Goal:** Brief aprobado; docs y estándares vivos investigados; arquitectura adversarial, costuras de interfaz y modelo de amenaza/RoE aprobados.
- [ ] **Phase 1 — Scaffolding & Guides:** Mapa de archivos + Slices 0..N; bootstrap, harness de pruebas y `.env.example` en verde; guía toy-domain de Slice 0/1 revisada.
- [ ] **Phase 2 — Fast, Testable, Scalable MVP:** Slices verticales completos; Tier 1/2/3 y checks estáticos en verde; demo del MVP verificada.
- [ ] **Phase 3 — Basic AuthN & AuthZ:** `docs/auth-matrix.md` completo; AuthN/AuthZ fail-closed; pruebas positivas y negativas en verde.
- [ ] **Phase 4 — Launch to Production / Safe Lab:** `docs/launch-readiness.md` verificado al 100%; pipeline, observabilidad, límites, rollback/reset y prueba viva o de aislamiento.

## Estado de Fase 0

- [x] Intake del video normalizado en `docs/investigation-brief.md` (borrador).
- [x] Investigación de fuentes primarias con URLs y fecha 2026-12-25, registrada en el brief.
- [ ] Ronda de aclaración respondida (modo, laboratorio, repo, forma del MVP, tracks).
- [ ] `docs/investigation-brief.md` aprobado.
- [ ] `docs/architecture.md` redactado y aprobado.

La Fase 1 no empieza hasta cerrar esta lista. Las guías de `docs/tutorials/` se escriben en Fase 1, una por slice, con un dominio juguete distinto del assessment real.

## Nota sobre el repositorio actual

El código en `src/` es la aplicación Angular de cafés. Esta rama solo añade los artefactos de Fase 0 del tutorial. No modifica esa aplicación.
