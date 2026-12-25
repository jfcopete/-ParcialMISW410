# Aurora Ledger — Architecture

> Estado: **aprobada el 2026-12-25**.
> Track A. Modo: Co-Builder. Investigación: 2026-12-25.
> Certificado del laboratorio: importado a ACM. El probe usa el DNS del balanceador y registra el desajuste de nombre como hallazgo aparte.
> La app de cafés en `src/` queda fuera de este diseño.

## 1. Overview & Lean MVP vs. Scale-Out Split

- **Lean MVP:** un stack CloudFormation en la cuenta AWS del alumno levanta Aurora Ledger, una banca minorista ficticia. Un motor Python, ejecutado en local, descubre solo los hosts de la allowlist que ese stack escribe, arma el inventario, clasifica, prioriza y genera el informe. Un portal FastAPI en `127.0.0.1` permite recorrer el resultado.
- **Scale-Out Path:** el mismo motor acepta otro adaptador de inventario (más cuentas, Azure, CBOM CycloneDX completo) y otro adaptador de informe. El portal puede publicarse detrás de autenticación. Nada de eso entra en el MVP.

## 2. Adversarial Review & Key Trade-Offs

- **Qué se recorta:** Organizations, AWS Private CA, RDS, EKS, Config conformance packs, escaneo de Internet y un segundo proveedor cloud. Private CA añade una CA gestionada que el assessment no necesita para observar un certificado de listener. RDS duplicaría el backend sin cambiar la pregunta criptográfica del MVP: el dato en reposo ya se observa en S3.
- **Qué se conserva desde el día 1:** allowlist fail-closed, separación entre intercambio de claves y firma, evidencia citada, datos sintéticos, destrucción del stack, y el portal sin exposición pública.
- **Postura del laboratorio:** el listener HTTPS se crea con una política TLS clásica explícita, por ejemplo `ELBSecurityPolicy-TLS13-1-2-2021-06`, y un certificado ACM RSA o ECDSA. Así el assessment tiene un hallazgo real y reproducible. La política PQ queda como recomendación de la hoja de ruta, no como estado inicial. No se habilita TLS 1.0 ni 1.1: el laboratorio enseña riesgo cuántico sobre una postura clásica todavía usual, no un servicio roto hoy.
- **Certificado:** decisión cerrada. Se importa a ACM un certificado de laboratorio y el probe se hace contra el DNS del balanceador, registrando el desajuste de nombre como hallazgo aparte. La clave privada se genera fuera de git y se pasa al despliegue por un archivo local ignorado.
- **Costo:** ALB y una instancia pequeña generan costo mientras el stack existe. El MVP incluye etiqueta de proyecto, alarma de presupuesto y `destroy`. El despliegue espera a que existan credenciales AWS y a que el slice del laboratorio esté listo. La región por defecto sigue siendo `us-east-1`.

## 3. System & Trust-Boundary Diagram

```text
[Operador]
    |  credenciales AWS solo en el entorno, nunca en git
    v
[Motor local + portal 127.0.0.1] --allowlist fail-closed--> 
    |
    |  HTTPS de observación, un handshake, sin payload de clientes
    v
+------------------------- cuenta AWS del alumno -------------------------+
|  Internet --HTTPS--> ALB (cert ACM, política TLS clásica del lab)       |
|                         |                                               |
|                         v                                               |
|                   backend EC2 (app Aurora Ledger, datos sintéticos)     |
|                         |                                               |
|                         v                                               |
|                   S3 estados de cuenta (SSE-S3 AES-256)                 |
|                                                                         |
|  connection logs del ALB --> bucket de logs (evidencia tls_keyexchange) |
+-------------------------------------------------------------------------+

Fuera de alcance: cualquier host que el stack no haya escrito en la allowlist.
```

## 4. Verified Stack & Standards (Researched 2026-12-25)

| Component / Standard | Choice & Verified Baseline | Rationale | Primary Source URL |
| --- | --- | --- | --- |
| Clasificación PQC | ML-KEM, ML-DSA, SLH-DSA; RSA/ECDSA/ECDH como clave pública vulnerable a CRQC | El assessment necesita una regla NIST, no una opinión del video | https://csrc.nist.gov/projects/post-quantum-cryptography |
| Calendario | IR 8547 final, octubre 2026 | Distingue deprecado, no permitido y riesgo harvest-now | https://csrc.nist.gov/pubs/ir/8547/final |
| Balanceador | ALB con listener HTTPS, certificado y `SslPolicy` explícita | El video pide load balancer y certificados; la política decide el intercambio | https://docs.aws.amazon.com/elasticloadbalancing/latest/application/create-https-listener.html |
| Evidencia negociada | Connection logs, campo `tls_keyexchange` | TLS 1.3 no pone el grupo en el nombre de la cipher suite | https://docs.aws.amazon.com/elasticloadbalancing/latest/application/load-balancer-connection-logs.html |
| Certificado | ACM público o certificado importado a ACM | ACM se integra con el ALB; hoy esos certificados siguen siendo firma clásica | https://docs.aws.amazon.com/acm/latest/userguide/acm-overview.html |
| Reposo | S3 con SSE-S3 AES-256 por defecto | Cubre “encrypted storage” sin inventar un riesgo de Shor sobre AES-256 | https://docs.aws.amazon.com/AmazonS3/latest/userguide/default-bucket-encryption.html |
| Probe local | Python 3.12 `ssl` + `cryptography` 51.0.1; OpenSSL 3.5+ si se observa el grupo en el cliente | Este entorno tiene OpenSSL 3.0.13 y no puede afirmar un grupo híbrido por sí solo | https://docs.python.org/3/library/ssl.html |
| Portal | FastAPI 0.168.4, Python >= 3.11 | Portal local pequeño, con validación de entrada | https://pypi.org/project/fastapi/ |
| Inventario | JSON propio con campos CBOM; export CycloneDX queda como adaptador | NCCoE pide inventario; CycloneDX es el formato de intercambio | https://cyclonedx.org/capabilities/cbom/ |
| Portal seguro | OWASP ASVS 5.0.0, aplicado en Fase 3 | El MVP no publica el portal; la autenticación llega después | https://asvs.owasp.org/ |

## 5. Interface Seams (MVP -> Scale-Out Adapter Table)

| Concern | Interface / Contract | MVP Adapter | Production / Scale-Out Adapter |
| --- | --- | --- | --- |
| Alcance | `TargetAllowlist` | Hosts escritos por el stack Aurora Ledger | Allowlist firmada por cuenta y entorno |
| Discovery TLS | `TlsObserver` | Handshake allowlisted + logs del ALB del lab | Más listeners, NLB, API Gateway |
| Inventario cloud | `CryptoInventorySource` | Describe de ALB, ACM y S3 de un stack | Organizations, Config, otras nubes |
| Clasificación | `QuantumClassifier` | Reglas NIST IR 8547 / FIPS 203-205 | Política corporativa y CNSA 2.0 |
| Informe | `ReportWriter` | Markdown + JSON | PDF, ticket, CBOM CycloneDX |
| Portal | `AssessmentView` | FastAPI en `127.0.0.1` | Portal autenticado detrás de TLS |

## 6. Track-Specific Threat & Safety Model

- **Primary Threats (Track A, ASVS 5.0.0):** el portal, cuando exista, no debe filtrar el inventario a un anónimo en red; la entrada del operador no debe convertirse en un destino de probe; las credenciales AWS no deben aparecer en logs ni en el informe; el laboratorio no debe servir datos reales.
- **Deterministic Controls:** deny-by-default en la allowlist antes de abrir un socket; un solo handshake por endpoint y por corrida; redacción de secretos; el clasificador separa `weak-now`, `quantum-vulnerable`, `hybrid-or-pqc`, `symmetric-ok` y `unobserved`.
- **Containment:** discovery solo contra la allowlist del stack. Prohibido reutilizar el motor contra terceros. El portal del MVP no escucha fuera de loopback. El stack se destruye al cerrar la demo.
- **RoE operativo:** cuenta AWS del alumno, región acordada, tag `project=aurora-ledger`, presupuesto con aviso, y prohibición de dejar el ALB encendido sin dueño.

## 7. Complete MVP File Map

Todo el código nuevo vive en `quantum-readiness/`. La cifra es el mapa previsto, no archivos ya creados.

```text
quantum-readiness/
  README.md
  pyproject.toml
  .env.example
  infra/aurora-ledger.yaml          # VPC mínima, ALB, ACM o cert importado, EC2, S3, logs, budget
  infra/allowlist.example.json
  src/aurora_assess/allowlist.py
  src/aurora_assess/tls_observer.py
  src/aurora_assess/aws_inventory.py
  src/aurora_assess/inventory.py
  src/aurora_assess/classifier.py
  src/aurora_assess/prioritize.py
  src/aurora_assess/report.py
  src/aurora_assess/cli.py
  src/aurora_portal/app.py
  src/aurora_portal/templates/      # inventario, hallazgo, roadmap
  lab/backend/                      # app sintética de Aurora Ledger
  tests/                            # allowlist, clasificación, informe, portal
  docs/runbooks/lab-destroy.md
```

## 8. Decisiones que cierran la Fase 0

Aprobadas el 2026-12-25: Co-Builder, AWS, carpeta `quantum-readiness/`, portal local, Track A con discovery allowlisted, y certificado de laboratorio importado a ACM.
