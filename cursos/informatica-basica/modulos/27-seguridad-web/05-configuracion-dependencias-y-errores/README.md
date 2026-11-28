# Configuración, dependencias y errores

## Objetivos de aprendizaje

- **5.1** Evitar las configuraciones inseguras más comunes.
- **5.2** Vigilar las dependencias y la cadena de suministro.
- **5.3** Tratar los errores sin filtrar información y fallando cerrado.
- **5.4** Registrar los eventos de seguridad y alertar.

## Configuración (A02)

Fallos típicos:

- **Modo depuración** en producción, con trazas y consolas interactivas.
- Credenciales **por defecto** (`admin/admin`) o servicios de administración expuestos a Internet.
- Listados de directorios, ficheros de copia (`.bak`, `.git/`) accesibles.
- Faltan **cabeceras** de seguridad: `Content-Security-Policy`, `Strict-Transport-Security`, `X-Content-Type-Options: nosniff`.
- CORS abierto a cualquier origen con credenciales.
- Permisos de nube demasiado amplios (un almacenamiento público por error).

La defensa es **automatizar** la configuración (infraestructura como código, imágenes base endurecidas) para que cada entorno sea igual y revisable, en vez de ajustar servidores a mano.

## Dependencias y cadena de suministro (A03)

La mayor parte del código que ejecutas no lo has escrito tú. `pip-audit` 2.10 sobre `requests==2.19.0`:

```text
requests 2.19.0  PYSEC-2018-28   2.20.0
requests 2.19.0  PYSEC-2023-74   2.31.0
requests 2.19.0  PYSEC-2026-1873 2.32.0
requests 2.19.0  PYSEC-2026-1872 2.32.4
requests 2.19.0  PYSEC-2026-2275 2.33.0
```

Cinco avisos de seguridad con su versión corregida. Medidas:

- **Análisis en la CI**: `pip-audit`, `npm audit`, OWASP Dependency-Check, Dependabot o Renovate para proponer actualizaciones.
- **Fichero de bloqueo** y versiones fijadas: sabes exactamente qué ejecutas.
- **SBOM** (lista de componentes, por ejemplo en formato CycloneDX) para saber en minutos si te afecta un aviso nuevo.
- Cuidado con los paquetes **maliciosos**: nombres parecidos a los populares (*typosquatting*), mantenedores comprometidos. Revisa antes de añadir dependencias.
- Proteger la **tubería** misma: acciones fijadas por SHA, permisos mínimos y artefactos firmados (tema de CI/CD; A08 cubre la integridad del software y los datos).

## Errores (A10)

**Filtrar información**. La ruta vulnerable devuelve detalles internos al fallar:

```text
GET /v/dividir?a=1&b=0
→ {"error":"ZeroDivisionError('division by zero')","consulta":"select * from cuentas where saldo > 0","version":"sqlite 3.53.1"}
```

Tipos de excepción, consultas y versiones ayudan a un atacante a preparar el siguiente paso. FastAPI, por defecto, responde solo `500 Internal Server Error` ante una excepción no capturada: el cliente recibe un mensaje genérico y el detalle va al **registro del servidor**, con un identificador para relacionarlos.

**Fallar abierto**. Un control de permisos que, ante un error, **permite**:

```python
def puede_ver_abierto(usuario, recurso):
    try:
        return consultar_permisos(usuario, recurso)
    except Exception:
        return True          # falla abierto

def puede_ver_cerrado(usuario, recurso):
    try:
        return consultar_permisos(usuario, recurso)
    except Exception:
        return False         # falla cerrado
```

Con el servicio de permisos caído, el primero devolvió `True` y el segundo `False`. Un fallo del control de seguridad nunca debe conceder acceso. Lo mismo vale para transacciones a medias: si un paso falla, deshaz los anteriores.

## Registro y alertas (A09)

Sin registro, un ataque pasa inadvertido durante meses. Registra los **eventos de seguridad**: inicios de sesión fallidos y correctos, cambios de permisos, accesos denegados, errores de validación repetidos. Con usuario, origen y `trace_id`, y **sin** contraseñas ni tokens (tema de observabilidad). Y **alerta** cuando hay patrones: cientos de accesos denegados de una misma IP, un pico de 404 en `/s/pedidos/…` (alguien enumerando).

## Puntos clave

- Sin modo depuración ni credenciales por defecto en producción; cabeceras de seguridad; configuración automatizada.
- Analiza las dependencias en la CI, fija versiones y mantén un SBOM.
- Al cliente, errores genéricos; el detalle, al registro.
- Los controles de seguridad fallan cerrados.
- Registra los eventos de seguridad y alerta por patrones.

## Referencias

- OWASP, [A02:2025 Security Misconfiguration](https://owasp.org/Top10/2025/A02_2025-Security_Misconfiguration/).
- OWASP, [A03:2025 Software Supply Chain Failures](https://owasp.org/Top10/2025/A03_2025-Software_Supply_Chain_Failures/).
- OWASP, [A09:2025 Security Logging and Alerting Failures](https://owasp.org/Top10/2025/A09_2025-Security_Logging_and_Alerting_Failures/).
- OWASP, [A10:2025 Mishandling of Exceptional Conditions](https://owasp.org/Top10/2025/A10_2025-Mishandling_of_Exceptional_Conditions/).
- OWASP, [HTTP Security Headers Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html) y [Error Handling Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Error_Handling_Cheat_Sheet.html).
