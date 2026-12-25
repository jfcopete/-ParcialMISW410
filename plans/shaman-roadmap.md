# Shaman Project Roadmap — Quantum Readiness Assessment (Aurora Ledger)

- **Primary Track:** Track A | **Secondary Track:** ninguno; discovery solo sobre allowlist del laboratorio
- **Current Phase:** Phase 1 | **Active Slice:** Slice 0
- **Active Build Mode:** Co-Builder
- **Per-Phase Mode Map:** P0: Collaborative | P1: Co-Builder | P2: Co-Builder | P3: Co-Builder | P4: Co-Builder

## Phase-Exit Gates

- [x] **Phase 0 — Investigate Goal:** Brief y arquitectura aprobados el 2026-12-25; certificado importado a ACM; investigación fechada.
- [ ] **Phase 1 — Scaffolding & Guides:** Mapa de archivos + Slices 0..N; bootstrap, harness de pruebas y `.env.example` en verde; guía toy-domain de Slice 0/1 revisada.
- [ ] **Phase 2 — Fast, Testable, Scalable MVP:** Slices verticales completos; Tier 1/2/3 y checks estáticos en verde; demo del MVP verificada.
- [ ] **Phase 3 — Basic AuthN & AuthZ:** `docs/auth-matrix.md` completo; AuthN/AuthZ fail-closed; pruebas positivas y negativas en verde.
- [ ] **Phase 4 — Launch to Production / Safe Lab:** `docs/launch-readiness.md` verificado al 100%; pipeline, observabilidad, límites, rollback/reset y prueba viva.

## Three-Tier Verification Matrix

| Tier | Scope | Cost & Speed | Role |
| --- | --- | --- | --- |
| Tier 1: Offline Unit & Contract | Allowlist, esquema de inventario, clasificador, priorización, redacción de secretos | $0, menos de 2 s | Ciclo Red-Green |
| Tier 2: Mocked-External Integration | Inventario AWS con dobles, portal HTTP en proceso, informe | $0, menos de 5 s | Fallos deterministas y límites |
| Tier 3: Live Smoke | Stack AWS del laboratorio, un handshake allowlisted, portal en `127.0.0.1` | Cuenta AWS y runtime real | Prueba de punta a punta |

## Complete MVP File Map

```text
quantum-readiness/
  README.md
  pyproject.toml
  .env.example
  .gitignore
  infra/aurora-ledger.yaml
  infra/allowlist.example.json
  src/aurora_assess/__init__.py
  src/aurora_assess/allowlist.py
  src/aurora_assess/tls_observer.py
  src/aurora_assess/aws_inventory.py
  src/aurora_assess/inventory.py
  src/aurora_assess/classifier.py
  src/aurora_assess/prioritize.py
  src/aurora_assess/report.py
  src/aurora_assess/cli.py
  src/aurora_portal/app.py
  src/aurora_portal/templates/
  lab/backend/
  tests/
  docs/runbooks/lab-destroy.md
```

## Vertical Slices (2–5 Files Per Slice)

### Slice 0 — Bootstrap, Tooling & Safety Hygiene (Phase 1)
- **Build Mode:** Co-Builder | **Scaffolding:** High
- **Goal:** Entorno Python reproducible, pytest, Ruff, mypy, `.env.example` sin secretos.
- **Docs to Research:** packaging.python.org pyproject, pytest 9.2.0, Ruff 0.17.8, mypy 2.5.0
- **Toy Domain:** kiosco meteorológico de una feria
- **Files Touched:** `pyproject.toml`, `.env.example`, `.gitignore`, `README.md`, `src/aurora_assess/__init__.py`, `tests/test_bootstrap.py`
- **Tier 1/2 Red Criteria:** el paquete no importa, o `.env.example` contiene un secreto
- **Tier 3 Check:** `pytest`, `ruff check` y `mypy` en el entorno virtual local

### Slice 1 — Allowlist fail-closed (Phase 2)
- **Build Mode:** Co-Builder | **Scaffolding:** High
- **Goal:** Ningún probe sale si el host no está en la allowlist del laboratorio.
- **Docs to Research:** OWASP ASVS 5.0.0, allowlist del stack
- **Toy Domain:** despachador de buses urbanos
- **Files Touched:** `src/aurora_assess/allowlist.py`, `tests/test_allowlist.py`, `infra/allowlist.example.json`
- **Tier 1/2 Red Criteria:** un host ajeno es aceptado, o una allowlist vacía permite el probe
- **Tier 3 Check:** la CLI rechaza un host fuera de lista sin abrir un socket

### Slice 2 — Contrato de inventario (Phase 2)
- **Build Mode:** Co-Builder | **Scaffolding:** High
- **Goal:** Cada hallazgo tiene dueño, algoritmo, propósito, protocolo y evidencia.
- **Docs to Research:** NCCoE inventory FAQ, CycloneDX CBOM
- **Toy Domain:** inventario de cerraduras de un museo
- **Files Touched:** `src/aurora_assess/inventory.py`, `tests/test_inventory.py`
- **Tier 1/2 Red Criteria:** un hallazgo sin propósito o sin evidencia se acepta
- **Tier 3 Check:** serializar y releer un inventario de ejemplo

### Slice 3 — Observación TLS por fixture (Phase 2)
- **Build Mode:** Co-Builder | **Scaffolding:** Medium
- **Goal:** Separar versión TLS, cipher suite, grupo de intercambio y firma del certificado.
- **Docs to Research:** Python `ssl`, OpenSSL 3.5 groups, ALB connection logs
- **Toy Domain:** taquilla de un cine que registra el protocolo de cada venta
- **Files Touched:** `src/aurora_assess/tls_observer.py`, `tests/test_tls_observer.py`, `tests/fixtures/tls_observation.json`
- **Tier 1/2 Red Criteria:** TLS 1.3 se clasifica solo por el nombre de la cipher suite
- **Tier 3 Check:** diferido al slice del laboratorio vivo; aquí se usan fixtures

### Slice 4 — Clasificador cuántico (Phase 2)
- **Build Mode:** Co-Builder | **Scaffolding:** Medium
- **Goal:** Etiquetar `weak-now`, `quantum-vulnerable`, `hybrid-or-pqc`, `symmetric-ok` y `unobserved`.
- **Docs to Research:** NIST IR 8547, FIPS 203/204/205
- **Toy Domain:** semáforo de una ciclovía
- **Files Touched:** `src/aurora_assess/classifier.py`, `tests/test_classifier.py`
- **Tier 1/2 Red Criteria:** AES-256 queda como vulnerable a Shor, o un grupo no observado se marca híbrido
- **Tier 3 Check:** clasificar el inventario fixture de punta a punta

### Slice 5 — Priorización e informe (Phase 2)
- **Build Mode:** Co-Builder | **Scaffolding:** Medium
- **Goal:** Ordenar por confidencialidad, vida útil, exposición y criticidad, y escribir Markdown.
- **Docs to Research:** CISA quantum-readiness roadmap
- **Toy Domain:** cola de mantenimiento de un acuario
- **Files Touched:** `src/aurora_assess/prioritize.py`, `src/aurora_assess/report.py`, `tests/test_report.py`
- **Tier 1/2 Red Criteria:** un dato de larga vida y expuesto queda detrás de un hallazgo simétrico aceptable
- **Tier 3 Check:** el informe nombra evidencia y deja fuera de alcance lo no observado

### Slice 6 — Inventario AWS con dobles (Phase 2)
- **Build Mode:** Co-Builder | **Scaffolding:** Medium
- **Goal:** Leer política del listener, certificado ACM y cifrado S3 sin llamar a AWS en las pruebas.
- **Docs to Research:** ALB listener, ACM, S3 default encryption
- **Toy Domain:** registro de calderas de un invernadero
- **Files Touched:** `src/aurora_assess/aws_inventory.py`, `tests/test_aws_inventory.py`, `tests/fixtures/aws_lab.json`
- **Tier 1/2 Red Criteria:** una respuesta incompleta se inventa como PQ-ready
- **Tier 3 Check:** más adelante, describe real del stack; aquí solo el doble

### Slice 7 — Portal local de lectura (Phase 2)
- **Build Mode:** Co-Builder | **Scaffolding:** Low
- **Goal:** Recorrer inventario, priorización e informe en `127.0.0.1`.
- **Docs to Research:** FastAPI 0.168.4
- **Toy Domain:** panel de una biblioteca de barrio
- **Files Touched:** `src/aurora_portal/app.py`, `src/aurora_portal/templates/`, `tests/test_portal.py`
- **Tier 1/2 Red Criteria:** el portal acepta un host de probe escrito por el visitante
- **Tier 3 Check:** abrir el portal local y recorrer un assessment fixture

### Slice 8 — Laboratorio AWS y backend sintético (Phase 2)
- **Build Mode:** Co-Builder | **Scaffolding:** Low
- **Goal:** CloudFormation de Aurora Ledger con certificado importado, ALB clásico, EC2, S3 y logs.
- **Docs to Research:** CloudFormation listener, ACM import, ALB security policies
- **Toy Domain:** maqueta de un faro costero
- **Files Touched:** `infra/aurora-ledger.yaml`, `lab/backend/`, `docs/runbooks/lab-destroy.md`, `src/aurora_assess/cli.py`
- **Tier 1/2 Red Criteria:** la plantilla deja la política TLS implícita o publica la clave privada
- **Tier 3 Check:** desplegar solo con credenciales del alumno, observar el ALB allowlisted y destruir el stack

### Slice 9 — AuthN/AuthZ del portal (Phase 3)
- **Build Mode:** Co-Builder
- **Goal:** El portal falla cerrado. Un visitante anónimo no lee el inventario.
- **Files Touched:** se detallan al entrar en Fase 3
- **Tier 1/2 Red Criteria:** acceso sin sesión, o lectura cruzada
- **Tier 3 Check:** login local y rechazo anónimo

### Slice 10 — Lanzamiento contenido (Phase 4)
- **Build Mode:** Co-Builder
- **Goal:** Runbook de destroy, presupuesto, portal en loopback y evidencia de humo.
- **Files Touched:** se detallan al entrar en Fase 4

## Estado de Fase 1

- [x] Roadmap con mapa de archivos, slices y matriz de tres niveles.
- [x] Bootstrap local verificado: `pytest` 2 passed, `ruff check` limpio, `mypy` sin errores.
- [x] Guía de Slice 0 escrita en `docs/tutorials/slice-0-bootstrap.md`.
- [x] Guía de Slice 1 escrita en `docs/tutorials/slice-1-allowlist.md`.
- [ ] Guías de Slice 0 y Slice 1 revisadas por el alumno antes de las pruebas Red de la allowlist.
