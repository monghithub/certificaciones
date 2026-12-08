# Plan de temas de Informática Básica

Hoja de ruta viva del curso: qué temas hay, en qué estado están y cuáles se quieren escribir. Hasta el 2026-12-08 vivía
en la biblioteca `conocimiento`, que se integró en este curso y se archivó. El responsable aprobó el plan completo el
2026-11-18, así que los temas se redactan sin una propuesta de OpenSpec previa; los cambios de la consola sí pasan por
OpenSpec. Esta lista no es un compromiso: se reordena según interese. Las reglas para escribir están en
[AGENTS.md](AGENTS.md).

## Criterios (decididos el 2026-11-18)

- **Áreas prioritarias:** arquitectura, programación, plataformas, y datos e IA, además de las herramientas de identidad (Keycloak, Microsoft Entra ID) donde apliquen.
- **Fuera de alcance:** los servicios de **AWS** y **Azure** como plataforma, que tienen sus propios cursos en este repositorio (AIF-C01, CLF-C02, AI-901). Aquí solo se citan cuando un tema los necesite como ejemplo.
- **Nivel mixto:** cada tema declara el suyo (básico, intermedio o avanzado), y conviven temas de repaso para perfiles sénior con temas desde cero.
- **Lenguajes de los ejemplos:**
  - Java con Spring Boot como principal en arquitectura y *backend*;
  - Python en datos, IA y *scripts*;
  - JavaScript o TypeScript en *frontend* y Node;
  - pseudocódigo o diagramas cuando el concepto no dependa del lenguaje.

## Temas escritos

Estado: 🟢 revisado · 🔍 pendiente de revisión independiente (`estado: en-revision` en su `tema.yaml`; se quita al
aprobarlo y aquí pasa a 🟢).

| Área | Tema | Nivel | Estado | Notas |
|---|---|---|---|---|
| Arquitectura | [Arquitectura hexagonal](modulos/10-arquitectura-hexagonal/) | intermedio | 🟢 | 6 lecciones y 48 ejercicios. Ejemplos en Java 21 con Spring Boot, compilados y probados |
| Arquitectura | [Domain-Driven Design táctico y estratégico](modulos/13-domain-driven-design/) | avanzado | 🟢 | 5 lecciones y 40 ejercicios. Agregado, eventos, concurrencia y capa anticorrupción ejecutados con Java 25 |
| Arquitectura | [Microservicios: límites, integración y datos](modulos/14-microservicios/) | avanzado | 🟢 | 5 lecciones y 40 ejercicios. Fallo en cascada, interruptor e idempotencia medidos con dos servicios reales |
| Arquitectura | [Arquitectura dirigida por eventos](modulos/09-arquitectura-dirigida-por-eventos/) | intermedio | 🟢 | 4 lecciones y 32 ejercicios. Outbox probado con PostgreSQL 17 y Kafka 4.1 |
| Arquitectura | [Estilos de arquitectura comparados](modulos/12-estilos-de-arquitectura/) | intermedio | 🟢 | 5 lecciones y 40 ejercicios. Límites comprobados con import-linter y Spring Modulith |
| Programación | [Principios SOLID](modulos/01-principios-solid/) | básico | 🟢 | 6 lecciones y 48 ejercicios, en Java y Python. Requisito de hexagonal |
| Programación | [Patrones de diseño](modulos/02-patrones-de-diseno/) | intermedio | 🟢 | 5 lecciones y 87 ejercicios: los 23 patrones de la GoF. Singleton a fondo, con laboratorio en JDK 25, Spring Framework 7.1 y Spring Boot 4.2. Requisito: SOLID |
| Programación | [Pruebas](modulos/03-pruebas/) | intermedio | 🟢 | 5 lecciones y 40 ejercicios. pytest 9.2 y Testcontainers ejecutados |
| Programación | [Algoritmos y estructuras de datos](modulos/00-algoritmos-y-estructuras/) | básico | 🟢 | 5 lecciones y 40 ejercicios. Rendimiento medido con Python 3.15 y Java 25 |
| Lenguajes | [Java moderno (17 a 25)](modulos/05-java-moderno/) | intermedio | 🟢 | 5 lecciones y 40 ejercicios. Todo compilado y ejecutado con JDK 25 |
| Lenguajes | [Spring Boot en profundidad](modulos/07-spring-boot/) | intermedio | 🟢 | 5 lecciones y 40 ejercicios. Aplicación probada con Spring Boot 4.1.2 y Java 25 |
| Lenguajes | [Python para backend](modulos/06-python-backend/) | intermedio | 🟢 | 5 lecciones y 40 ejercicios. Ejecutado con Python 3.15 y FastAPI 0.165 |
| Lenguajes | [TypeScript](modulos/04-typescript/) | básico | 🟢 | 5 lecciones y 40 ejercicios. Comprobado con TypeScript 7.0 y Node 26 |
| Plataformas | [Contenedores y Docker](modulos/28-contenedores-docker/) | básico | 🟢 | 5 lecciones y 40 ejercicios. Comandos comprobados con Docker 29 y Compose 5 |
| Plataformas | [Kubernetes](modulos/31-kubernetes/) | intermedio | 🟢 | 5 lecciones y 40 ejercicios. Manifiestos probados en un clúster kind con Kubernetes 1.37 |
| Plataformas | [CI/CD y GitOps](modulos/30-ci-cd-y-gitops/) | intermedio | 🟢 | 5 lecciones y 40 ejercicios. Probado con actionlint y con Argo CD 3.6 en kind |
| Plataformas | [Observabilidad: logs, métricas y trazas](modulos/32-observabilidad/) | intermedio | 🟢 | 5 lecciones y 40 ejercicios. Laboratorio con OpenTelemetry, Collector, Jaeger y Prometheus |
| Datos | [SQL y modelado relacional](modulos/16-sql-y-modelado/) | básico | 🟢 | 5 lecciones y 40 ejercicios. Consultas ejecutadas en PostgreSQL 17 |
| Datos | [Transacciones, aislamiento y concurrencia](modulos/20-transacciones-y-concurrencia/) | avanzado | 🟢 | 4 lecciones y 32 ejercicios. Anomalías reproducidas con sesiones concurrentes en PostgreSQL 17 |
| Datos | [Bases de datos NoSQL](modulos/17-bases-de-datos-nosql/) | intermedio | 🟢 | 5 lecciones y 40 ejercicios. Probado con MongoDB 9.0 y Redis 8.10 |
| Datos | [Mensajería: colas y Kafka](modulos/19-mensajeria-y-kafka/) | intermedio | 🟢 | 4 lecciones y 32 ejercicios. Comprobado con Kafka 4.1 |
| IA | [LLM, RAG y agentes](modulos/35-llm-rag-y-agentes/) | intermedio | 🟢 | 5 lecciones y 40 ejercicios. Probado con un Ollama local aparte, sin tocar el Qwen de titan |
| IA | [Contexto de código para agentes](modulos/36-contexto-de-codigo-para-agentes/) | intermedio | 🔍 | 5 lecciones y 43 ejercicios. Repomix, Serena, codebase-memory-mcp, Claude Context, Code Context Engine y open-codebase-index, con prácticas en contenedor sin ejecutar (comprobarlas es parte del aprendizaje). Pendiente de revisión |
| IA | [Agentes y MCP](modulos/40-agentes-y-mcp/) | intermedio | 🔍 | 5 lecciones y 40 ejercicios. Revisión 2026-07-28 de MCP. Práctica en contenedor sin ejecutar. Pendiente de revisión |
| Seguridad | [Seguridad de la IA](modulos/37-seguridad-de-la-ia/) | intermedio | 🔍 | 5 lecciones y 40 ejercicios. OWASP 2026, ATLAS y NIST AI RMF. Prácticas en contenedor sin ejecutar. Pendiente de revisión |
| Plataformas | [FinOps](modulos/38-finops/) | intermedio | 🔍 | 4 lecciones y 32 ejercicios. Práctica con OpenCost en kind sin ejecutar. Pendiente de revisión |
| Plataformas | [Ingeniería de plataformas](modulos/39-ingenieria-de-plataformas/) | intermedio | 🔍 | 4 lecciones y 32 ejercicios. Práctica con Backstage sin ejecutar. Pendiente de revisión |
| Plataformas | [Virtualización y aislamiento](modulos/41-virtualizacion-y-aislamiento/) | intermedio | 🔍 | 7 lecciones y 56 ejercicios. Seis prácticas ejecutadas; Kata y RuntimeClass, sin ejecutar. Pendiente de revisión |
| Plataformas | [Infraestructura como código](modulos/44-infraestructura-como-codigo/) | intermedio | 🔍 | 6 lecciones y 59 ejercicios. Terraform 1.17 y OpenTofu 1.13 con proveedores locales y backend `pg`, ejecutados en Docker; S3 y OIDC solo validados. Pendiente de revisión |
| Arquitectura | [Clean Architecture](modulos/43-arquitectura-limpia/) | avanzado | 🔍 | 6 lecciones y 67 ejercicios. Servicio de préstamos en Spring Boot 4.2 y Java 21 con ArchUnit 1.5, compilado y probado. Pendiente de revisión |
| Programación | [Programación funcional](modulos/42-programacion-funcional/) | intermedio | 🔍 | 6 lecciones y 65 ejercicios. Java 25, Python 3.14 y TypeScript con tsc 7, ejecutados; pruebas de propiedades con Hypothesis. Pendiente de revisión |
| Seguridad | [OAuth 2.0 y OpenID Connect](modulos/26-oauth2-y-oidc/) | intermedio | 🟢 | 5 lecciones y 40 ejercicios. Flujos comprobados contra Keycloak 26.4. Requisito de Keycloak y Entra ID |
| Seguridad | [Keycloak](modulos/24-keycloak/) | intermedio | 🟢 | 5 lecciones y 40 ejercicios. Probado con Keycloak 26.4 y una API Spring Boot 3.4 real |
| Seguridad | [Microsoft Entra ID para desarrolladores](modulos/25-entra-id-desarrolladores/) | intermedio | 🟢 | 5 lecciones y 40 ejercicios, contrastados con Microsoft Learn y el descubrimiento público de Entra ID |
| Seguridad | [Seguridad en aplicaciones web (OWASP)](modulos/27-seguridad-web/) | intermedio | 🟢 | 5 lecciones y 40 ejercicios. OWASP Top 10:2025, con cada ataque reproducido en una aplicación local |
| Redes | [HTTP y la web](modulos/21-http-y-la-web/) | básico | 🟢 | 5 lecciones y 43 ejercicios. Comprobado con curl 8.18, Chromium (caché, cookies SameSite y CORS) y nginx 1.27 con HTTP/2 |
| Redes | [TCP/IP, DNS y TLS](modulos/22-tcp-ip-dns-y-tls/) | intermedio | 🟢 | 5 lecciones y 42 ejercicios. Probado con dig, ss, openssl 3.5 y curl, y con los certificados defectuosos de badssl.com |
| Prácticas | [Git en profundidad](modulos/33-git-en-profundidad/) | básico | 🟢 | 5 lecciones y 42 ejercicios. Cada comando ejecutado con Git 2.53, incluido un remoto con dos clones |
| Arquitectura | [Diseño de APIs](modulos/11-diseno-de-apis/) | intermedio | 🟢 | 5 lecciones y 40 ejercicios. API real en Spring Boot 4.2 con springdoc 3.2.1, y gRPC con grpcio 1.85 |
| Plataformas | [Linux y shell para desarrolladores](modulos/29-linux-y-shell/) | básico | 🟢 | 5 lecciones y 40 ejercicios. Probado en Ubuntu 26.04 con bash 5.3, ShellCheck 0.11 y systemd |
| Arquitectura | [Sistemas distribuidos](modulos/15-sistemas-distribuidos/) | avanzado | 🟢 | 5 lecciones y 40 ejercicios. Fallos provocados en un clúster de etcd 3.6.6 de tres nodos |
| Datos | [Caché y rendimiento](modulos/18-cache-y-rendimiento/) | intermedio | 🟢 | 5 lecciones y 40 ejercicios. Medido con Python y Redis 8.10 |
| Seguridad | [Criptografía aplicada](modulos/23-criptografia-aplicada/) | intermedio | 🟢 | 5 lecciones y 40 ejercicios. Cada error reproducido con cryptography 50, argon2-cffi, bcrypt 5, PyJWT y OpenSSL 3.5 |
| Prácticas | [Código limpio y refactorización](modulos/34-codigo-limpio-y-refactorizacion/) | intermedio | 🟢 | 8 lecciones y 72 ejercicios. Refactorización de una función heredada con Python 3.12, ruff 0.17.6, radon 6.0.1 y pytest 9.2. Lecciones 6 a 8 (errores; comentarios, documentación y formato; clases, cohesión y revisión de código), pendientes de revisión |
| Lenguajes | [Concurrencia en Java](modulos/08-concurrencia-en-java/) | avanzado | 🟢 | 5 lecciones y 40 ejercicios. Ejecutado con JDK 25.0.5, y con JDK 21 para comparar el pinning |
| IA | [Machine learning: fundamentos prácticos](modulos/47-machine-learning/) | intermedio | 🔍 | 5 lecciones y 50 ejercicios. Medido con scikit-learn 1.9.1 y Python 3.15. Pendiente de revisión |
| Datos | [Ingeniería de datos: pipelines y análisis](modulos/46-ingenieria-de-datos/) | intermedio | 🔍 | 5 lecciones y 45 ejercicios. Medido con DuckDB 2.0.1, Polars 2.1, dbt-core 1.12.7 y Dagster 1.13. Pendiente de revisión |
| Lenguajes | [React con TypeScript](modulos/45-react-con-typescript/) | intermedio | 🔍 | 5 lecciones y 45 ejercicios. Probado con React 19.3, TypeScript 7.0, Vite 8.3, Vitest 5.1 y Chromium. Pendiente de revisión |

## Temas planificados

Están en [planificados.yaml](planificados.yaml), con sus requisitos. Al escribir uno, se crea su módulo y se quita de
esa lista.

| Tema | Nivel | Requisitos | Notas |
|---|---|---|---|
| Spring Security | intermedio | 07-spring-boot, 26-oauth2-y-oidc | Autenticación y autorización en Spring Boot - cadena de filtros, sesiones frente a JWT, servidor de recursos OAuth 2.0, autorización por método y pruebas con usuarios simulados. |
| Event sourcing y CQRS | avanzado | 09-arquitectura-dirigida-por-eventos, 13-domain-driven-design | A fondo (Arquitectura dirigida por eventos solo los presenta). Guardar eventos en lugar de estado, proyecciones, separar lectura y escritura, versionado de eventos y cuándo no compensa. |
| Procesamiento de flujos de eventos | avanzado | 19-mensajeria-y-kafka, event-sourcing-y-cqrs | Ventanas, estado y tiempo de evento con Kafka Streams o Flink; exactamente una vez y reprocesado. |
| Rendimiento de la JVM | avanzado | 05-java-moderno, 08-concurrencia-en-java | Recolectores de basura, JIT, perfilado con JFR y async-profiler, y microbenchmarks con JMH. |
| Seguridad de la cadena de suministro de software | intermedio | 30-ci-cd-y-gitops, 28-contenedores-docker, 27-seguridad-web | Dependencias vulnerables, SBOM, firmas de artefactos e imágenes (Sigstore), SLSA y escaneo en la integración continua. |
