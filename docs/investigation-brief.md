# Investigation Brief — Quantum Readiness Assessment (Aurora Ledger)

> Estado: **borrador de Fase 0**. Pendiente de aprobación del alumno.
> Fecha de investigación: 2026-12-25.

## 1. Source Input Summary

- **Input Type:** Video (transcript del Short + transcript del video completo enlazado)
- **Source Reference:**
  - Short: https://youtube.com/shorts/HVyflEu7pzQ — *Stand Out in Quantum Security with a Cloud Project* (Cloud Security Guy, 1:28, publicado 2026-12-24)
  - Video completo citado en la descripción: https://youtu.be/qtp9pMcbOUQ — *If I Were Learning Quantum Security in 2027, I'd Start Here* (11:24, publicado 2026-12-20)
- **Distilled Core Concept:**
  - El short es el paso 5 de una ruta de carrera: construir un proyecto demostrable, no solo un título en LinkedIn.
  - El proyecto recomendado es un **quantum readiness assessment** de un entorno cloud pequeño que represente una empresa ficticia de servicios financieros.
  - El laboratorio debe incluir, como mínimo: aplicación web, balanceador de carga, certificados digitales, almacenamiento cifrado y backend.
  - El trabajo se demuestra en cinco actos: **descubrir** dependencias criptográficas (TLS y equivalentes), **documentar** un inventario criptográfico, **evaluar** dependencias de algoritmos de clave pública vulnerables a un computador cuántico criptográficamente relevante, **priorizar** con impacto de negocio y confidencialidad de datos, y **reportar** una hoja de ruta de migración basada en riesgo.
  - El video largo añade el marco de habilidades: discovery, evaluación de riesgo cuántico, crypto-agility y planificación de migración. También separa seguridad cuántica de computación cuántica, y exige entender TLS/PKI clásicos antes de PQC.
- **Hidden Assumptions & Gaps Identified:**
  - El video no elige AWS o Azure, ni un lenguaje, ni un formato de entregable (repo, informe, herramienta).
  - No define si el laboratorio debe vivir en una cuenta cloud real (con costo) o en un laboratorio local que imite esos servicios.
  - No nombra estándares. Para que el assessment sea defendible en 2026–2027 hay que anclarlo en NIST FIPS 203/204/205, NIST IR 8547 (final, octubre 2026), la hoja conjunta CISA/NSA/NIST de quantum-readiness, y un inventario con campos de CBOM.
  - “Descubrir TLS” no basta: un inventario útil registra algoritmo, propósito (establecimiento de clave vs firma), versión de protocolo, certificado, dueño del sistema, sensibilidad y vida útil de los datos.
  - El intercambio de claves híbrido (por ejemplo X25519MLKEM768) protege la confidencialidad de la sesión. El certificado del servidor puede seguir siendo RSA o ECDSA. Son hallazgos distintos.
  - AES-256 y hashes modernos no se tratan igual que RSA/ECC. El assessment debe clasificar, no marcar “toda la criptografía” como rota.
  - Escanear o inventariar sistemas ajenos queda fuera. El laboratorio es ficticio y de uso autorizado únicamente sobre objetivos propios o allowlisted.
  - El repositorio actual (`-ParcialMISW410`) es una app Angular 16 de cafés (MISW410). No implementa este assessment. Reutilizarlo o empezar un proyecto nuevo es una decisión abierta.

## 2. Project Classification & Build Mode

- **Primary Track (propuesto, no aprobado):** Track A — aplicación/herramienta web de assessment, con laboratorio local-first.
- **Secondary Track (propuesto, no aprobado):** Track E solo en su regla más estricta de alcance: el discovery activo (handshake TLS u observación equivalente) queda limitado a una allowlist del laboratorio ficticio. No hay explotación ofensiva ni objetivos de terceros. Si el laboratorio se construye con criptografía deliberadamente débil para enseñar el hallazgo, aplica también la contención de Track B (loopback, datos sintéticos, reset). La regla más estricta gana.
- **Default Build Mode:** pendiente. Para un tutorial, la recomendación es `Learner-Builds` en Fases 2 y 3, y `Co-Builder` solo si se pide andamiaje o infraestructura.
- **Per-Phase Mode Overrides:** pendientes.
- **Target Stack:** pendiente. Candidato local-first: laboratorio reproducible (contenedores o procesos locales) + motor de assessment + inventario + informe. Cloud real (AWS o Azure) queda como adaptador de Fase de escala, no como requisito del MVP, salvo que se confirme cuenta y presupuesto.
- **Learner / Team Strengths (for bridge analogies):** el repo actual muestra Angular 16, TypeScript, servicios HTTP y pruebas Karma/Jasmine. Las analogías del tutorial pueden partir de ese stack aunque el motor del assessment no tenga que ser Angular.

## 3. Goals, Non-Goals & Success Criteria

- **Concrete MVP Demo ("Done" for Phase 2) — propuesto:**
  1. Levantar el laboratorio ficticio **Aurora Ledger** (banca minorista inventada) con los cinco componentes del video.
  2. Ejecutar discovery únicamente contra la allowlist del laboratorio.
  3. Producir un inventario criptográfico con dueño, algoritmo, propósito, protocolo y evidencia.
  4. Clasificar cada hallazgo: vulnerable hoy, vulnerable a CRQC, híbrido/PQC, o simétrico aceptable; separar key exchange de firma de certificado.
  5. Priorizar con confidencialidad, vida útil del dato (harvest-now-decrypt-later), exposición y criticidad.
  6. Emitir un informe y una hoja de ruta por oleadas que un entrevistador pueda recorrer desde el repo.
- **In Scope (MVP -> Production/Safe-Lab):**
  - Laboratorio sintético de Aurora Ledger.
  - Discovery allowlisted de TLS/certificados y de configuración declarada de almacenamiento cifrado y backend.
  - Inventario, clasificación NIST, priorización, informe y roadmap.
  - Tutorial Shaman por slices, con dominio juguete distinto en cada guía.
  - Más adelante: autenticación del portal de assessment, y lanzamiento local o cloud contenido.
- **Explicit Non-Goals (Deferred or Out of Scope):**
  - Construir un computador cuántico, circuitos o derivaciones matemáticas de Shor.
  - Migrar de verdad una organización real a ML-KEM / ML-DSA.
  - Escanear Internet, universidades, bancos o cualquier sistema sin autorización escrita.
  - Romper TLS, extraer claves privadas o demostrar exploits.
  - Certificaciones comerciales o el curso de pago mencionado en el video.
  - Multi-cloud enterprise, HSM reales, o PKI de producción.
- **Constraints:**
  - Local-first y datos sintéticos. Sin secretos reales en git.
  - Cualquier probe de red solo a `127.0.0.1` o a hosts de la allowlist del laboratorio.
  - El tutorial debe poder seguirse sin cuenta cloud, salvo que el alumno confirme lo contrario.

## 4. Initial Threat, Safety & Compliance Model

- **Assets & Sensitive Data:** inventario criptográfico del laboratorio (aunque sea ficticio, enseña un mapa de dependencias), certificados y claves de laboratorio, futuros credenciales del portal, informes. No hay PII real.
- **Untrusted Inputs & Trust Boundaries:** banners y certificados TLS del laboratorio, archivos de inventario editables, entrada del operador, cualquier futura UI. El motor no confía en el nombre del algoritmo que declare un archivo sin contrastarlo con evidencia cuando el discovery está activo.
- **Containment / Rules of Engagement (borrador, obligatorio si hay discovery activo):**
  - Objetivos autorizados: solo el laboratorio Aurora Ledger en esta máquina o en la cuenta cloud que el alumno declare por escrito.
  - Prohibido: rangos públicos, dominios de terceros, extracción de claves, downgrade attacks, denegación de servicio, persistencia.
  - Condición de parada: destino fuera de allowlist, error de alcance, o petición del operador.
  - El laboratorio no se publica en `0.0.0.0` ni en una LAN compartida.

## 5. Clarifying Questions (Ask Only What Input Left Open)

- [ ] ¿Modo de construcción por defecto: `Learner-Builds` (tú escribes el código; el tutorial no spoilea) o `Co-Builder` (construimos juntos)?
- [ ] ¿Laboratorio local sin costo, o laboratorio real en AWS, en Azure, o ambos como adaptador posterior?
- [ ] ¿Este repo de cafés se queda intacto y el assessment vive en una carpeta nueva, o prefieres un proyecto aparte?
- [ ] ¿El “done” del MVP es CLI + inventario + informe, o también un portal web para recorrer el assessment en una entrevista?
- [ ] ¿Confirmas Track A como primario, con discovery solo sobre allowlist del laboratorio ficticio?

## 6. Fuentes primarias consultadas (2026-12-25)

| Tema | Fuente | URL |
| --- | --- | --- |
| Estándares PQC vigentes | NIST PQC project (actualizado 2026-12-14) | https://csrc.nist.gov/projects/post-quantum-cryptography |
| ML-KEM | FIPS 203 (2024-08-13) | https://csrc.nist.gov/pubs/fips/203/final |
| ML-DSA | FIPS 204 (2024-08-13) | https://csrc.nist.gov/pubs/fips/204/final |
| SLH-DSA | FIPS 205 (2024-08-13) | https://csrc.nist.gov/pubs/fips/205/final |
| Transición y plazos | NIST IR 8547 final (octubre 2026) | https://csrc.nist.gov/pubs/ir/8547/final |
| PDF de IR 8547 | NIST IR 8547 | https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf |
| Inventario y migración | NCCoE PQC FAQ (actualizado 2026-12-23) | https://pages.nist.gov/nccoe-migration-post-quantum-cryptography/FAQ/index.html |
| Roadmap organizacional | CISA/NSA/NIST Quantum-Readiness | https://www.cisa.gov/resources-tools/resources/quantum-readiness-migration-post-quantum-cryptography |
| Discovery automatizado | CISA ACDI strategy | https://www.cisa.gov/resources-tools/resources/strategy-migrating-automated-post-quantum-cryptography-discovery-and-inventory-tools |
| Inventario inmediato | NSA advisory (2026-12-02) | https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/ |
| Agilidad e híbridos | Microsoft SAF (2026-12-16) | https://learn.microsoft.com/en-us/security/saf/foundations/post-quantum-cryptography-readiness |
| TLS cloud y política PQ | AWS ALB security policies | https://docs.aws.amazon.com/elasticloadbalancing/latest/application/describe-ssl-policies.html |
| Priorización TLS en AWS | AWS Security Blog (2026-05-14) | https://aws.amazon.com/blogs/security/automating-post-quantum-cryptography-readiness-using-aws-config/ |
| CBOM | CycloneDX CBOM | https://cyclonedx.org/capabilities/cbom/ |
| AppSec del futuro portal | OWASP ASVS 5.0.0 | https://asvs.owasp.org/ |

### Hechos de esas fuentes que el tutorial debe respetar

- NIST publicó en agosto de 2024 los estándares FIPS 203 (ML-KEM), FIPS 204 (ML-DSA) y FIPS 205 (SLH-DSA). ML-KEM-768 es el conjunto de parámetros por defecto recomendado en IR 8547.
- IR 8547 (final, octubre 2026): RSA, ECDSA, EdDSA y el establecimiento de claves DH/MQV/RSA en los tamaños cubiertos quedan deprecados después de 2030 y no permitidos después de 2035 bajo estándares NIST. “Deprecated” significa que el dueño del dato debe evaluar el riesgo; no significa que el algoritmo ya esté roto hoy.
- TLS es prioridad temprana. Un intercambio híbrido puede seguir el camino de validación descrito por NIST si al menos una entrada viene de un esquema aprobado como ML-KEM. Eso no migra por sí solo la firma del certificado.
- CISA, NSA y NIST piden roadmap, inventario criptográfico y conversación con proveedores. NSA (2026-12-02) ordena inventariar dependencias de clave pública, firmas y validación de firmware, y exigir crypto-agility.
- Un inventario útil cubre protocolos, algoritmos, claves, certificados, librerías, datos protegidos y dependencias. CBOM (CycloneDX) es el formato de intercambio citado por NCCoE.
- En AWS, las políticas de balanceador con `PQ` en el nombre ofrecen intercambio híbrido post-cuántico solo en TLS 1.3. Un cliente en TLS 1.2 sobre esa misma política sigue con intercambio clásico. El assessment debe registrar lo negociado, no solo el nombre de la política.
- Microsoft SAF (2026-12-16) define crypto-agility como descubrir, priorizar y cambiar algoritmos, y recomienda híbridos mientras dure la transición.
