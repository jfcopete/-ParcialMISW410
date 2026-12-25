# Tutorial Shaman — Orientación de Fase 0

> Proyecto: quantum readiness assessment de **Aurora Ledger**, una financiera ficticia.
> Fuente: https://youtube.com/shorts/HVyflEu7pzQ y el video completo https://youtu.be/qtp9pMcbOUQ
> Modo: todavía no hay modo de construcción activo. Esta guía orienta; no es una slice de implementación.
> Investigación verificada: 2026-12-25.

Shaman no entrega la solución del proyecto en la primera página. Primero fija el objetivo, el alcance y las reglas de seguridad. El código y las pruebas llegan después, slice por slice, cuando apruebes el brief y la arquitectura.

## Qué pide el video, en una frase

Construir un laboratorio cloud pequeño de una empresa financiera ficticia y demostrar, con evidencia, que sabes descubrir, inventariar, evaluar, priorizar y reportar su preparación frente a un computador cuántico criptográficamente relevante.

El short es el paso 5 de la ruta del video largo. Los pasos anteriores importan porque el assessment falla si se saltan:

1. Aprender lo clásico que vas a inventariar: TLS, PKI, certificados, y la diferencia entre confidencialidad en tránsito y firma.
2. Conocer los reemplazos NIST: ML-KEM para establecer secretos, ML-DSA y SLH-DSA para firmas, y el uso temporal de híbridos.
3. Practicar las cuatro habilidades del puesto: discovery, evaluación de riesgo, crypto-agility y plan de migración.
4. Elegir una especialidad. Este proyecto es la especialidad de cloud security aplicada a dependencias criptográficas.

## Los cinco actos del assessment

| Acto del video | Pregunta que debes poder responder | Evidencia mínima en el repo |
| --- | --- | --- |
| Discovery | ¿Dónde usa criptografía Aurora Ledger? | Lista de endpoints, certificados y almacenes observados, solo dentro del laboratorio |
| Document | ¿Quedó escrito de forma repetible? | Inventario con dueño, algoritmo, propósito, protocolo y fuente de la evidencia |
| Assess | ¿Qué depende de clave pública vulnerable a Shor? | Clasificación separada de intercambio de claves, firma y cifrado simétrico |
| Prioritize | ¿Qué se migra primero y por qué? | Puntaje con confidencialidad, vida útil del dato, exposición y criticidad |
| Report | ¿Qué haría el CISO el próximo trimestre? | Informe y hoja de ruta por oleadas, con supuestos y fuera de alcance |

## Laboratorio mínimo que describe el video

Aurora Ledger necesita estos cinco componentes, aunque el MVP los simule en local:

1. Aplicación web de banca ficticia.
2. Balanceador o terminación TLS delante de esa aplicación.
3. Certificados digitales del laboratorio.
4. Almacenamiento cifrado.
5. Backend.

Un hallazgo típico que el assessment debe saber separar: el balanceador puede negociar intercambio híbrido en TLS 1.3 y, al mismo tiempo, presentar un certificado RSA o ECDSA. Lo primero reduce harvest-now-decrypt-later en tránsito. Lo segundo sigue siendo una dependencia de firma clásica.

## Reglas que este tutorial no negocia

- Solo se observa el laboratorio propio o una allowlist declarada. Un assessment no es permiso para escanear terceros.
- No se extraen claves privadas ni se intenta romper TLS.
- Los datos, clientes y saldos de Aurora Ledger son sintéticos.
- AES y hashes actuales no se clasifican como “rotos por Shor” solo por existir. El riesgo cuántico de Shor cae sobre RSA, Diffie-Hellman de cuerpo finito y criptografía de curva elíptica. Grover reduce el margen de la búsqueda simétrica; por eso se registra el tamaño, no se trata igual que RSA.
- “Deprecated” en NIST IR 8547 no significa “roto esta semana”. Significa que el dueño del dato tiene que decidir con el riesgo delante, dentro de un calendario.

## Cómo se va a enseñar

Cuando cierres la Fase 0, cada slice tendrá una guía en `docs/tutorials/` con un dominio juguete que no es banca ni cloud. El objetivo es aprender el patrón (inventario, clasificación, allowlist, priorización) y luego aplicarlo tú al laboratorio real del proyecto.

En modo `Learner-Builds`, las guías no incluyen el código de Aurora Ledger. En modo `Co-Builder`, construimos el slice juntos y explicamos cada decisión.

## Qué tienes que decidir ahora

Responde la ronda de Fase 0:

1. ¿`Learner-Builds` o `Co-Builder`?
2. ¿Laboratorio local, AWS, Azure, o local primero y cloud después?
3. ¿Carpeta nueva dentro de este repo, o proyecto aparte? La app de cafés no se toca salvo que pidas lo contrario.
4. ¿MVP con CLI, inventario e informe, o también portal web?
5. ¿Track A con discovery allowlisted?

Con esas respuestas se cierra el brief, se escribe `docs/architecture.md` y recién entonces empieza el tutorial de Slice 0.

## Fuentes para leer antes de aprobar

- NIST IR 8547: https://csrc.nist.gov/pubs/ir/8547/final
- NIST PQC: https://csrc.nist.gov/projects/post-quantum-cryptography
- NCCoE, inventario criptográfico: https://pages.nist.gov/nccoe-migration-post-quantum-cryptography/FAQ/index.html
- CISA quantum-readiness: https://www.cisa.gov/resources-tools/resources/quantum-readiness-migration-post-quantum-cryptography
- AWS ALB y políticas PQ: https://docs.aws.amazon.com/elasticloadbalancing/latest/application/describe-ssl-policies.html
