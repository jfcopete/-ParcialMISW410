# Shaman Project Roadmap — Quantum Readiness Assessment (Aurora Ledger)

- **Primary Track:** Track A | **Secondary Track:** ninguno; discovery solo sobre allowlist del laboratorio
- **Current Phase:** Phase 0 | **Active Slice:** ninguno
- **Active Build Mode:** Co-Builder
- **Per-Phase Mode Map:** P0: Collaborative | P1: Co-Builder | P2: Co-Builder | P3: Co-Builder | P4: Co-Builder

## Phase-Exit Gates

- [ ] **Phase 0 — Investigate Goal:** Brief con decisiones registradas; docs investigados el 2026-12-25; `docs/architecture.md` redactado y pendiente de aprobación.
- [ ] **Phase 1 — Scaffolding & Guides:** Mapa de archivos + Slices 0..N; bootstrap, harness de pruebas y `.env.example` en verde; guía toy-domain de Slice 0/1 revisada.
- [ ] **Phase 2 — Fast, Testable, Scalable MVP:** Slices verticales completos; Tier 1/2/3 y checks estáticos en verde; demo del MVP verificada.
- [ ] **Phase 3 — Basic AuthN & AuthZ:** `docs/auth-matrix.md` completo; AuthN/AuthZ fail-closed; pruebas positivas y negativas en verde.
- [ ] **Phase 4 — Launch to Production / Safe Lab:** `docs/launch-readiness.md` verificado al 100%; pipeline, observabilidad, límites, rollback/reset y prueba viva.

## Estado de Fase 0

- [x] Intake del video normalizado en `docs/investigation-brief.md`.
- [x] Investigación de fuentes primarias con URLs y fecha 2026-12-25.
- [x] Ronda de aclaración respondida: Co-Builder, AWS, carpeta nueva, portal, Track A allowlisted.
- [x] `docs/architecture.md` redactado.
- [ ] `docs/architecture.md` aprobado, incluida la vía del certificado ACM.

La Fase 1 no empieza hasta esa aprobación. No se crea infraestructura AWS antes.

## Decisiones cerradas

- El assessment vive en `quantum-readiness/`.
- `src/` de la app de cafés no se modifica.
- El portal del MVP corre en local. El laboratorio sí vive en AWS.
