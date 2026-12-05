"""Modelo de datos: usuarios, progreso de lectura, intentos de cuestionario, consultas a Claude e incidencias."""
from datetime import datetime, timezone

from sqlalchemy import JSON, Boolean, DateTime, ForeignKey, Integer, String, Text, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .db import Base

ROLES = ("admin", "estudiante")


def ahora() -> datetime:
    return datetime.now(timezone.utc).replace(tzinfo=None)


class Usuario(Base):
    __tablename__ = "usuario"
    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(64), unique=True, index=True)
    nombre: Mapped[str] = mapped_column(String(128))
    rol: Mapped[str] = mapped_column(String(16))
    password_hash: Mapped[str] = mapped_column(String(256))
    activo: Mapped[bool] = mapped_column(Boolean, default=True)
    debe_cambiar_password: Mapped[bool] = mapped_column(Boolean, default=True)
    creado: Mapped[datetime] = mapped_column(DateTime, default=ahora)
    ultimo_acceso: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
    # Se guarda en la cookie al entrar; cambiarla (nueva contraseña o restablecimiento) invalida las sesiones abiertas.
    sesion_version: Mapped[int] = mapped_column(Integer, default=0, server_default="0")
    # Correo con el que el proxy de autenticación identifica al usuario (ACCESO_CABECERA_EMAIL). Opcional y único.
    email: Mapped[str | None] = mapped_column(String(254), unique=True, index=True, nullable=True)


class Matricula(Base):
    """Acceso de un usuario a un curso. El curso se identifica por su slug (viven en el sistema de ficheros)."""
    __tablename__ = "matricula"
    __table_args__ = (UniqueConstraint("usuario_id", "curso"),)
    id: Mapped[int] = mapped_column(primary_key=True)
    usuario_id: Mapped[int] = mapped_column(ForeignKey("usuario.id", ondelete="CASCADE"), index=True)
    curso: Mapped[str] = mapped_column(String(64))
    creado: Mapped[datetime] = mapped_column(DateTime, default=ahora)


class ProgresoLectura(Base):
    __tablename__ = "progreso_lectura"
    __table_args__ = (UniqueConstraint("usuario_id", "curso", "modulo", "seccion"),)
    id: Mapped[int] = mapped_column(primary_key=True)
    usuario_id: Mapped[int] = mapped_column(ForeignKey("usuario.id", ondelete="CASCADE"), index=True)
    curso: Mapped[str] = mapped_column(String(64))
    modulo: Mapped[str] = mapped_column(String(64))
    seccion: Mapped[str] = mapped_column(String(64))
    completada: Mapped[bool] = mapped_column(Boolean, default=False)
    actualizado: Mapped[datetime] = mapped_column(DateTime, default=ahora)


class Intento(Base):
    __tablename__ = "intento"
    id: Mapped[int] = mapped_column(primary_key=True)
    usuario_id: Mapped[int] = mapped_column(ForeignKey("usuario.id", ondelete="CASCADE"), index=True)
    curso: Mapped[str] = mapped_column(String(64), index=True)
    modo: Mapped[str] = mapped_column(String(16))  # modulo | dominio | mixto | simulacro
    filtro: Mapped[str] = mapped_column(String(64), default="")
    inicio: Mapped[datetime] = mapped_column(DateTime, default=ahora)
    fin: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
    limite_segundos: Mapped[int | None] = mapped_column(Integer, nullable=True)
    preguntas: Mapped[list] = mapped_column(JSON)  # ids de pregunta en orden
    marcadas: Mapped[list | None] = mapped_column(JSON, nullable=True)  # simulacro: ids marcados para revisar
    respuestas: Mapped[list["IntentoRespuesta"]] = relationship(
        back_populates="intento", cascade="all, delete-orphan", order_by="IntentoRespuesta.id"
    )


class IntentoRespuesta(Base):
    __tablename__ = "intento_respuesta"
    __table_args__ = (UniqueConstraint("intento_id", "pregunta_id"),)
    id: Mapped[int] = mapped_column(primary_key=True)
    intento_id: Mapped[int] = mapped_column(ForeignKey("intento.id", ondelete="CASCADE"), index=True)
    pregunta_id: Mapped[str] = mapped_column(String(16))
    dominio: Mapped[int] = mapped_column(Integer)
    tarea: Mapped[str] = mapped_column(String(8))
    tipo: Mapped[str] = mapped_column(String(24))
    respuesta: Mapped[list] = mapped_column(JSON)
    correcta: Mapped[bool] = mapped_column(Boolean)
    # Fecha de la respuesta (repaso espaciado). Las filas anteriores a la migración 0005 no la tienen: se usa el inicio del intento.
    respondida: Mapped[datetime | None] = mapped_column(DateTime, nullable=True, default=ahora)
    intento: Mapped[Intento] = relationship(back_populates="respuestas")


ESTADOS_MENSAJE = ("pendiente", "procesando", "respondido", "error")


class Consulta(Base):
    """Conversación de un usuario con Claude sobre una pregunta de un curso (una por pregunta y usuario)."""
    __tablename__ = "consulta"
    __table_args__ = (UniqueConstraint("usuario_id", "curso", "pregunta_id"),)
    id: Mapped[int] = mapped_column(primary_key=True)
    usuario_id: Mapped[int] = mapped_column(ForeignKey("usuario.id", ondelete="CASCADE"), index=True)
    curso: Mapped[str] = mapped_column(String(64))
    pregunta_id: Mapped[str] = mapped_column(String(64))
    intento_id: Mapped[int | None] = mapped_column(ForeignKey("intento.id", ondelete="SET NULL"), nullable=True)
    sesion_claude: Mapped[str | None] = mapped_column(String(64), nullable=True)
    creada: Mapped[datetime] = mapped_column(DateTime, default=ahora)
    actualizada: Mapped[datetime] = mapped_column(DateTime, default=ahora)
    mensajes: Mapped[list["ConsultaMensaje"]] = relationship(
        back_populates="consulta", cascade="all, delete-orphan", order_by="ConsultaMensaje.id"
    )


class ConsultaMensaje(Base):
    """Mensaje de una consulta. `estado` solo tiene sentido en los del usuario (pendiente → procesando → respondido | error)."""
    __tablename__ = "consulta_mensaje"
    id: Mapped[int] = mapped_column(primary_key=True)
    consulta_id: Mapped[int] = mapped_column(ForeignKey("consulta.id", ondelete="CASCADE"), index=True)
    rol: Mapped[str] = mapped_column(String(16))  # usuario | claude
    texto: Mapped[str] = mapped_column(Text)
    estado: Mapped[str] = mapped_column(String(16), default="pendiente", index=True)
    intentos: Mapped[int] = mapped_column(Integer, default=0)  # fallos que cuentan para el tope de 3 (la cuota no cuenta)
    repartos: Mapped[int] = mapped_column(Integer, default=0)  # veces entregado al trabajador; identifica cada reparto
    error: Mapped[str | None] = mapped_column(Text, nullable=True)
    respondida_por: Mapped[int | None] = mapped_column(ForeignKey("consulta_mensaje.id"), nullable=True)
    creado: Mapped[datetime] = mapped_column(DateTime, default=ahora)
    actualizado: Mapped[datetime] = mapped_column(DateTime, default=ahora)  # último cambio de estado (recuperación de «procesando»)
    consulta: Mapped[Consulta] = relationship(back_populates="mensajes")


class ConsultaOlvido(Base):
    """Conversación borrada por un administrador que el trabajador aún no ha olvidado (caché de respuestas y sesión).
    Guarda lo necesario para encontrar sus restos en el trabajador; la fila se borra cuando este confirma."""
    __tablename__ = "consulta_olvido"
    id: Mapped[int] = mapped_column(primary_key=True)
    consulta_id: Mapped[int] = mapped_column(Integer)  # ya no existe: sin clave ajena
    curso: Mapped[str] = mapped_column(String(64))
    pregunta_id: Mapped[str] = mapped_column(String(64))
    texto: Mapped[str] = mapped_column(Text)  # primer mensaje del usuario, el que se guarda en la caché
    sesion_claude: Mapped[str | None] = mapped_column(String(64), nullable=True)
    creado: Mapped[datetime] = mapped_column(DateTime, default=ahora)


TIPOS_INCIDENCIA = {"error": "Dato o explicación incorrecta", "pregunta": "Pregunta o respuesta incorrecta",
                    "confuso": "Se entiende mal", "enlace": "Enlace o diagrama roto", "otro": "Otra cosa"}
ESTADOS_INCIDENCIA = {"abierta": "Abierta", "en_curso": "En revisión", "resuelta": "Resuelta", "descartada": "Descartada"}


class Incidencia(Base):
    """Error del contenido o de la consola que comunica un usuario desde la página donde lo ve. La revisa un
    administrador o una sesión de Claude (`python -m app.incidencias`), que la cierra con una nota que el usuario ve."""
    __tablename__ = "incidencia"
    id: Mapped[int] = mapped_column(primary_key=True)
    usuario_id: Mapped[int | None] = mapped_column(ForeignKey("usuario.id", ondelete="SET NULL"), nullable=True, index=True)
    curso: Mapped[str | None] = mapped_column(String(64), nullable=True)
    url: Mapped[str] = mapped_column(String(500))  # ruta de la página, con su ancla
    titulo: Mapped[str] = mapped_column(String(200), default="")  # título de la página
    pregunta_id: Mapped[str | None] = mapped_column(String(64), nullable=True)
    tipo: Mapped[str] = mapped_column(String(16))
    texto: Mapped[str] = mapped_column(Text)
    cita: Mapped[str | None] = mapped_column(Text, nullable=True)  # texto que el usuario tenía seleccionado
    estado: Mapped[str] = mapped_column(String(16), default="abierta", index=True)
    nota: Mapped[str | None] = mapped_column(Text, nullable=True)  # respuesta al cerrarla, visible para el usuario
    creada: Mapped[datetime] = mapped_column(DateTime, default=ahora)
    actualizada: Mapped[datetime] = mapped_column(DateTime, default=ahora)
