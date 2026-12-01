# Entrega continua

## Objetivos de aprendizaje

- **3.1** Distinguir entrega continua de despliegue continuo.
- **3.2** Construir una vez y promocionar el mismo artefacto entre entornos.
- **3.3** Versionar los artefactos y protegerlos.

## Entrega y despliegue continuos

- **Entrega continua**: el software está **siempre listo** para desplegarse en producción; desplegar es una decisión de negocio, a un clic.
- **Despliegue continuo**: cada cambio que supera la tubería llega a producción **automáticamente**, sin aprobación.

Martin Fowler insiste en no confundirlas: con entrega continua se puede desplegar a menudo, pero se elige cuándo. El despliegue continuo exige una confianza total en las pruebas y en la capacidad de detectar fallos y volver atrás.

## Construir una vez

La tubería **compila una sola vez** y el **mismo artefacto** pasa por todos los entornos. Lo que cambia entre entornos es la **configuración**, que llega por variables de entorno o secretos, como pide la metodología de los doce factores (separar construcción, publicación y ejecución).

```text
commit → CI → imagen tienda@sha256:9f2c… → pruebas → preproducción → producción
                                           (la misma imagen en todos los pasos)
```

Si se recompila para cada entorno, lo que llega a producción **no es** lo que se probó: otra versión de una dependencia, otro compilador, otra base.

Para que «el mismo» sea verificable, el artefacto se identifica por algo **inmutable**:

- Una etiqueta (`tienda:1.4.0`, `tienda:latest`) **se puede mover** a otra imagen.
- Un **digest** (`tienda@sha256:…`) es el hash del contenido: si cambia un byte, cambia el digest.

Despliega por digest, o usa un registro que impida sobrescribir etiquetas.

## Versiones

**Versionado semántico** (`MAYOR.MENOR.PARCHE`): se incrementa MAYOR con cambios incompatibles, MENOR con funcionalidad compatible y PARCHE con correcciones. Encaja con bibliotecas y APIs públicas. Para un servicio que se despliega varias veces al día, también vale un identificador basado en el commit (`2026.11.19-1aff8d5`): lo importante es que cada versión desplegada se pueda **rastrear hasta su commit**.

## La cadena de suministro

El artefacto puede manipularse entre que se construye y se despliega. **SLSA** (*Supply-chain Levels for Software Artifacts*) define niveles de garantía: construir en un servicio controlado, generar la **procedencia** (quién lo construyó, desde qué commit y cómo) y verificarla antes de desplegar. Herramientas como Sigstore cosign **firman** imágenes, y el clúster puede rechazar las que no estén firmadas.

## Puntos clave

- Entrega continua: siempre desplegable, se decide cuándo. Despliegue continuo: automático.
- Construye una vez y promociona el mismo artefacto; cambia solo la configuración.
- Las etiquetas se mueven, los digests no: despliega por digest.
- Cada versión debe poder rastrearse hasta su commit.
- Procedencia y firma (SLSA, cosign) protegen la cadena de suministro.

## Referencias

- Martin Fowler, [Continuous Delivery](https://martinfowler.com/bliki/ContinuousDelivery.html).
- The Twelve-Factor App, [Construir, publicar, ejecutar](https://12factor.net/es/build-release-run).
- [Versionado semántico 2.0.0](https://semver.org/lang/es/).
- [SLSA](https://slsa.dev/).
