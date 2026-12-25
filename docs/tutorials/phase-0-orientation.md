# Tutorial Shaman — Orientación de Fase 0

> Proyecto: quantum readiness assessment de **Aurora Ledger**.
> Fuente: https://youtube.com/shorts/HVyflEu7pzQ y https://youtu.be/qtp9pMcbOUQ
> Modo activo: **Co-Builder**.
> Investigación verificada: 2026-12-25.

Esta guía orienta. Todavía no implementa slices. La arquitectura está en `docs/architecture.md` y espera aprobación.

## Qué vas a poder demostrar

Al terminar el MVP deberías recorrer, en el portal local, un assessment de Aurora Ledger hecho sobre tu laboratorio AWS:

1. Discovery solo de ese laboratorio.
2. Inventario criptográfico con evidencia.
3. Clasificación que separa intercambio de claves, firma del certificado y cifrado en reposo.
4. Priorización por confidencialidad, vida útil del dato y criticidad.
5. Informe y hoja de ruta.

## Decisiones ya tomadas

- Construimos juntos, en modo Co-Builder.
- El laboratorio es AWS real, en tu cuenta.
- El código nuevo irá en `quantum-readiness/`. La app de cafés no se toca.
- El MVP incluye portal web local, además del inventario y el informe.
- Track A. El probe no sale de la allowlist del laboratorio.

## Tres distinciones que el assessment no puede mezclar

**Intercambio de claves y firma no son el mismo hallazgo.** Un listener puede negociar un grupo híbrido en TLS 1.3 y seguir presentando un certificado RSA. Lo primero reduce harvest-now-decrypt-later. Lo segundo sigue siendo firma clásica. AWS indica que los certificados post-cuánticos de ACM apuntan a 2027, así que un certificado ACM actual entra en el inventario como firma clásica.

**El nombre de la política no es la evidencia.** Una política con `PQ` en el nombre ofrece intercambio híbrido solo en TLS 1.3. Un cliente TLS 1.2 sobre esa política sigue con intercambio clásico. Por eso el diseño usa el grupo observado y el campo `tls_keyexchange` de los connection logs del ALB.

**AES-256 en S3 no se reporta como RSA.** S3 cifra objetos nuevos con SSE-S3 por defecto. El assessment registra ese control y reserva la prioridad alta para la clave pública que protege datos de larga vida en tránsito.

## Límite de observación de este entorno

El Python de trabajo enlaza OpenSSL 3.0.13. Esa versión no basta para afirmar que un handshake negoció X25519MLKEM768. El tutorial exigirá OpenSSL 3.5 o posterior para el probe de grupo, y tratará los logs del balanceador como segunda evidencia. Si falta ambas, el hallazgo se marca como no observado. No se completa con una suposición.

## Qué falta para empezar a construir

Aprueba `docs/architecture.md`. En esa misma respuesta, indica si el laboratorio usará un dominio tuyo con validación DNS en ACM, o un certificado de laboratorio importado a ACM.

Después de esa aprobación empieza la Fase 1: andamiaje en `quantum-readiness/`, sin desplegar AWS todavía, y la guía de Slice 0 con un dominio juguete distinto de la banca.

## Fuentes para leer antes de aprobar

- NIST IR 8547: https://csrc.nist.gov/pubs/ir/8547/final
- Políticas TLS del ALB: https://docs.aws.amazon.com/elasticloadbalancing/latest/application/describe-ssl-policies.html
- Connection logs del ALB: https://docs.aws.amazon.com/elasticloadbalancing/latest/application/load-balancer-connection-logs.html
- Cifrado por defecto de S3: https://docs.aws.amazon.com/AmazonS3/latest/userguide/default-bucket-encryption.html
- Plan PQC de AWS: https://aws.amazon.com/security/post-quantum-cryptography/
