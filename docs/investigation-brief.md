# Investigation Brief — Quantum Readiness Assessment (Aurora Ledger)

> Estado: **decisiones de alcance registradas**. La arquitectura queda pendiente de aprobación antes de la Fase 1.
> Fecha de investigación: 2026-12-25.
> Modo activo: **Co-Builder**.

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
  - El video no nombra estándares. El assessment se ancla en NIST FIPS 203/204/205, NIST IR 8547 (final, octubre 2026), CISA/NSA/NIST quantum-readiness, y campos de inventario alineados con CBOM.
  - “Descubrir TLS” no basta: hay que registrar algoritmo, propósito (establecimiento de clave frente a firma), versión de protocolo, certificado, dueño, sensibilidad y vida útil del dato.
  - El intercambio híbrido (por ejemplo X25519MLKEM768) protege la confidencialidad de la sesión. El certificado del servidor puede seguir siendo RSA o ECDSA. Son hallazgos distintos.
  - En TLS 1.3 el nombre de la cipher suite no incluye el intercambio de claves. El assessment tiene que observar el grupo negociado o leerlo en los connection logs del balanceador.
  - AES-256 no se clasifica igual que RSA o ECC.
  - Un certificado público de ACM exige un dominio que el alumno controle, o un certificado importado. El nombre DNS del balanceador no sustituye esa decisión.
  - El discovery activo solo puede tocar el laboratorio propio.
  - La app Angular de cafés en `src/` no forma parte de este proyecto.

## 2. Project Classification & Build Mode

- **Primary Track:** Track A — herramienta web de assessment y portal, sobre un laboratorio AWS de la financiera ficticia Aurora Ledger.
- **Secondary Track:** ninguno como track ofensivo. Se aplica la regla de alcance más estricta: el discovery activo solo contacta hosts de la allowlist del laboratorio. No hay explotación, ni laboratorio deliberadamente vulnerable de Track B.
- **Default Build Mode:** `Co-Builder`.
- **Per-Phase Mode Overrides:** Fases 1–4 en `Co-Builder`, salvo que se pida cambiar en un límite de fase o de slice.
- **Target Stack:** laboratorio AWS en una región, descrito con CloudFormation; motor de assessment y portal en Python 3.12 con FastAPI; inventario JSON alineado con CBOM; informe Markdown. El portal del MVP corre en local y lee el resultado del assessment. Publicarlo en AWS queda detrás de una costura, después del MVP.
- **Learner / Team Strengths (for bridge analogies):** Angular 16, TypeScript, servicios HTTP y pruebas Karma/Jasmine. Las analogías pueden partir de componentes, servicios y pruebas de ese stack.

## 3. Goals, Non-Goals & Success Criteria

- **Concrete MVP Demo ("Done" for Phase 2):**
  1. Desplegar en la cuenta AWS del alumno el laboratorio Aurora Ledger: aplicación web, Application Load Balancer, certificado, bucket S3 cifrado y backend, con datos sintéticos.
  2. Ejecutar discovery solo contra la allowlist de ese laboratorio.
  3. Producir inventario con dueño, algoritmo, propósito, protocolo y evidencia.
  4. Clasificar cada hallazgo y separar intercambio de claves, firma del certificado y cifrado simétrico en reposo.
  5. Priorizar con confidencialidad, vida útil del dato, exposición y criticidad.
  6. Recorrer en el portal local el inventario, la priorización, el informe y la hoja de ruta.
  7. Destruir el stack al terminar la demo, con un runbook de un comando.
- **In Scope (MVP -> Production/Safe-Lab):**
  - Laboratorio AWS sintético de Aurora Ledger.
  - Discovery allowlisted de TLS y certificados, más lectura de la configuración de cifrado en reposo y del backend.
  - Inventario, clasificación, priorización, informe, roadmap y portal local.
  - Tutorial por slices en modo Co-Builder.
  - Fase 3: autenticación y autorización del portal.
  - Fase 4: lanzamiento contenido, con el laboratorio destruible y el portal sin exposición pública anónima.
- **Explicit Non-Goals:**
  - Construir un computador cuántico o derivar Shor.
  - Migrar una organización real a ML-KEM o ML-DSA.
  - Escanear cualquier sistema fuera de la allowlist.
  - Romper TLS, extraer claves privadas o demostrar exploits.
  - AWS Private CA, Organizations, multi-cuenta, RDS o HSM en el MVP.
  - Publicar el portal de assessment en Internet durante el MVP.
- **Constraints:**
  - Datos sintéticos. Ningún secreto, clave privada ni access key en git.
  - El alumno aporta la cuenta AWS y asume el costo del laboratorio mientras exista. El stack incluye aviso de presupuesto y destrucción.
  - Región por defecto: `us-east-1`, salvo que el alumno indique otra antes del primer despliegue.
  - El discovery no arranca si el destino no está en la allowlist generada por el propio stack.

## 4. Initial Threat, Safety & Compliance Model

- **Assets & Sensitive Data:** inventario y informe del laboratorio, certificado y clave del laboratorio, credenciales AWS del operador, futura sesión del portal. No hay PII real. Los saldos y clientes de Aurora Ledger son inventados.
- **Untrusted Inputs & Trust Boundaries:** respuestas TLS del laboratorio, connection logs, plantillas y parámetros de CloudFormation, entrada del portal, variables de entorno. El clasificador no acepta un algoritmo declarado si la evidencia observada lo contradice; si no puede observar el grupo de TLS 1.3, marca el hallazgo como no observado.
- **Containment / Rules of Engagement:**
  - Objetivos autorizados: únicamente los endpoints que el stack de Aurora Ledger escribe en la allowlist, dentro de la cuenta AWS del alumno.
  - Prohibido: otros hosts, rangos, cuentas ajenas, extracción de claves, downgrade, denegación de servicio.
  - Parada: destino fuera de allowlist, credencial ausente, o petición del operador.
  - La aplicación bancaria ficticia puede ser alcanzable por HTTPS porque el assessment necesita observar su TLS. No contiene datos reales y se destruye con el stack.
  - El portal de assessment escucha en `127.0.0.1` durante el MVP.

## 5. Clarifying Questions

- [x] Modo de construcción: `Co-Builder`.
- [x] Laboratorio: AWS real.
- [x] Repo: carpeta nueva en este repositorio; la app de cafés se queda igual.
- [x] MVP: inventario, informe y roadmap, más portal web.
- [x] Track A con discovery solo sobre el laboratorio.

Queda abierta una decisión de despliegue, que no bloquea la arquitectura: dominio propio con validación DNS en ACM, o certificado de laboratorio importado a ACM y assessment contra el DNS del balanceador.

## 6. Fuentes primarias consultadas (2026-12-25)

| Tema | Fuente | URL |
| --- | --- | --- |
| Estándares PQC vigentes | NIST PQC project (actualizado 2026-12-14) | https://csrc.nist.gov/projects/post-quantum-cryptography |
| ML-KEM | FIPS 203 (2024-08-13) | https://csrc.nist.gov/pubs/fips/203/final |
| ML-DSA | FIPS 204 (2024-08-13) | https://csrc.nist.gov/pubs/fips/204/final |
| SLH-DSA | FIPS 205 (2024-08-13) | https://csrc.nist.gov/pubs/fips/205/final |
| Transición y plazos | NIST IR 8547 final (octubre 2026) | https://csrc.nist.gov/pubs/ir/8547/final |
| Inventario y migración | NCCoE PQC FAQ (actualizado 2026-12-23) | https://pages.nist.gov/nccoe-migration-post-quantum-cryptography/FAQ/index.html |
| Roadmap organizacional | CISA/NSA/NIST Quantum-Readiness | https://www.cisa.gov/resources-tools/resources/quantum-readiness-migration-post-quantum-cryptography |
| Discovery automatizado | CISA ACDI strategy | https://www.cisa.gov/resources-tools/resources/strategy-migrating-automated-post-quantum-cryptography-discovery-and-inventory-tools |
| Agilidad e híbridos | Microsoft SAF (2026-12-16) | https://learn.microsoft.com/en-us/security/saf/foundations/post-quantum-cryptography-readiness |
| Políticas TLS del ALB | AWS ALB security policies | https://docs.aws.amazon.com/elasticloadbalancing/latest/application/describe-ssl-policies.html |
| Listener HTTPS | AWS ALB HTTPS listener | https://docs.aws.amazon.com/elasticloadbalancing/latest/application/create-https-listener.html |
| Grupo negociado | AWS ALB connection logs, campo `tls_keyexchange` | https://docs.aws.amazon.com/elasticloadbalancing/latest/application/load-balancer-connection-logs.html |
| Certificados ACM | AWS Certificate Manager | https://docs.aws.amazon.com/acm/latest/userguide/acm-overview.html |
| Cifrado por defecto en S3 | Amazon S3 default encryption | https://docs.aws.amazon.com/AmazonS3/latest/userguide/default-bucket-encryption.html |
| TLS híbrido hacia KMS | AWS KMS post-quantum TLS | https://docs.aws.amazon.com/kms/latest/developerguide/pqtls.html |
| Plan PQC de AWS | AWS PQC | https://aws.amazon.com/security/post-quantum-cryptography/ |
| Aceleración PQC | AWS Security Blog (2026-12-16) | https://aws.amazon.com/blogs/security/accelerating-pqc-migration-on-aws/ |
| Observación TLS en Python | Python `ssl` (`getpeercert`, `cipher`; `group` en documentación 3.15) | https://docs.python.org/3/library/ssl.html |
| Grupos TLS | OpenSSL 3.5 `SSL_CONF_cmd` | https://docs.openssl.org/3.5/man3/SSL_CONF_cmd/ |
| Certificados en Python | cryptography 51.0.1, X.509 | https://cryptography.io/en/stable/x509/reference/ |
| Portal | FastAPI 0.168.4 (2026-12-21), Python >= 3.11 | https://pypi.org/project/fastapi/ |
| CBOM | CycloneDX CBOM | https://cyclonedx.org/capabilities/cbom/ |
| AppSec del portal | OWASP ASVS 5.0.0 | https://asvs.owasp.org/ |

### Hechos que la arquitectura debe respetar

- FIPS 203, 204 y 205 son los estándares PQC publicados. IR 8547 recomienda ML-KEM-768 por defecto y depreca, después de 2030, RSA, ECDSA, EdDSA y el establecimiento de claves DH/MQV/RSA en los tamaños cubiertos; los deja de permitir después de 2035 bajo estándares NIST.
- En ALB, una política con `PQ` en el nombre ofrece intercambio híbrido solo en TLS 1.3. Un cliente TLS 1.2 sobre esa política usa intercambio clásico. La consola propone `ELBSecurityPolicy-TLS13-1-2-Res-PQ-2025-09` para un listener HTTPS nuevo; CLI y CloudFormation no heredan ese valor si la plantilla no lo escribe.
- Los connection logs del ALB registran `tls_protocol`, `tls_cipher` y `tls_keyexchange`. Esa es la evidencia de lo que negociaron los clientes, distinta de lo que negocia el probe del assessment.
- ACM emite certificados públicos RSA y ECDSA. El blog de AWS del 2026-12-16 sitúa la emisión de certificados post-cuánticos en ACM hacia el 2027-12-31. Un certificado ACM actual es, por tanto, un hallazgo de firma clásica aunque el listener ya use una política PQ.
- S3 cifra objetos nuevos con SSE-S3 (AES-256) por defecto. AWS documenta que el cifrado simétrico de 256 bits en reposo no es el primer frente de la migración PQC; el riesgo aparece cuando una clave pública negocia ese secreto.
- El Python 3.12 de este entorno enlaza OpenSSL 3.0.13 y no expone `SSLSocket.group()`. Observar X25519MLKEM768 en el probe exige OpenSSL 3.5 o posterior, o bien los logs del balanceador. Si ninguna de las dos evidencias existe, el hallazgo queda como no observado.
