"""Configuración de la aplicación, leída de variables de entorno."""
import os
from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


class ConfiguracionError(RuntimeError):
    pass


def _entero(valor, defecto: int) -> int:
    if valor in (None, ""):
        return defecto
    try:
        n = int(valor)
    except ValueError:
        raise ConfiguracionError("PASSWORD_MIN_LENGTH debe ser un número entero") from None
    if n < 1:
        raise ConfiguracionError("PASSWORD_MIN_LENGTH debe ser al menos 1")
    return n


@dataclass(frozen=True)
class Settings:
    secret_key: str
    database_url: str = "sqlite:///data/app.db"
    courses_dir: Path = RAIZ / "cursos"
    schemas_dir: Path = RAIZ / "schemas"
    cookie_secure: bool = False
    session_max_age: int = 8 * 3600
    admin_username: str | None = None
    admin_password: str | None = None
    login_max_intentos: int = 5
    login_bloqueo_segundos: int = 300
    password_min_length: int = 10
    ejecutar_migraciones: bool = True
    acceso_libre_usuario: str | None = None  # solo para despliegues en red local: entra sin login como este usuario
    consultas_token: str | None = None  # activa «Preguntar a Claude» y protege la API interna del trabajador
    # Cabecera con el correo que pone un proxy de autenticación (p. ej., X-Auth-Request-Email de oauth2-proxy). Solo si
    # todas las peticiones pasan por ese proxy: sin él, cualquiera podría inventarse la cabecera.
    acceso_cabecera_email: str | None = None

    @classmethod
    def desde_entorno(cls, env=None) -> "Settings":
        env = os.environ if env is None else env
        clave = env.get("SECRET_KEY", "")
        if len(clave) < 32:
            raise ConfiguracionError("SECRET_KEY es obligatoria y debe tener al menos 32 caracteres")
        consultas = (env.get("CONSULTAS_TOKEN") or "").strip() or None
        if consultas and len(consultas) < 32:
            raise ConfiguracionError("CONSULTAS_TOKEN debe tener al menos 32 caracteres (o quedar vacío para desactivar las consultas)")
        return cls(
            secret_key=clave,
            database_url=env.get("DATABASE_URL", cls.database_url),
            courses_dir=Path(env.get("COURSES_DIR", str(RAIZ / "cursos"))),
            cookie_secure=env.get("COOKIE_SECURE", "false").lower() in ("1", "true", "yes"),
            password_min_length=_entero(env.get("PASSWORD_MIN_LENGTH"), 10),
            admin_username=env.get("ADMIN_USERNAME") or None,
            admin_password=env.get("ADMIN_PASSWORD") or None,
            acceso_libre_usuario=(env.get("ACCESO_LIBRE_USUARIO") or "").strip().lower() or None,
            consultas_token=consultas,
            acceso_cabecera_email=(env.get("ACCESO_CABECERA_EMAIL") or "").strip() or None,
        )
