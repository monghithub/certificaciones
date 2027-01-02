"""Herramientas de un agente: contrato, validación de argumentos y ejecución."""
from collections.abc import Callable
from dataclasses import dataclass
from typing import Any, Literal

TIPOS: dict[str, type | tuple[type, ...]] = {"string": str, "integer": int, "number": (int, float), "boolean": bool,
                                             "array": list, "object": dict}


class ErrorHerramienta(Exception):
    """Error previsto, con un mensaje pensado para que el modelo pueda corregirse."""


@dataclass(frozen=True)
class Herramienta:
    nombre: str
    descripcion: str
    parametros: dict[str, dict[str, Any]]  # nombre -> subconjunto de JSON Schema: type, description, enum
    funcion: Callable[..., Any]
    obligatorios: tuple[str, ...] | None = None  # None: todos
    efecto: Literal["lectura", "escritura"] = "lectura"

    @property
    def requeridos(self) -> tuple[str, ...]:
        return tuple(self.parametros) if self.obligatorios is None else self.obligatorios

    def esquema(self) -> dict[str, Any]:
        """Descripción que recibe el modelo, en el formato de la API de chat de Ollama."""
        return {"type": "function", "function": {
            "name": self.nombre, "description": self.descripcion,
            "parameters": {"type": "object", "properties": self.parametros, "required": list(self.requeridos)}}}

    def validar(self, argumentos: dict[str, Any]) -> None:
        """Comprueba solo `type` (uno), `enum`, los obligatorios y los sobrantes. No es un validador completo de JSON Schema."""
        if not isinstance(argumentos, dict):  # un modelo real puede enviar otra cosa
            raise ErrorHerramienta("los argumentos deben ser un objeto JSON")
        for p in self.requeridos:
            if p not in argumentos:
                raise ErrorHerramienta(f"falta el parámetro «{p}»")
        for p, valor in argumentos.items():
            if p not in self.parametros:
                raise ErrorHerramienta(f"parámetro desconocido «{p}»; los válidos son: {', '.join(self.parametros)}")
            regla = self.parametros[p]
            tipo = regla.get("type")
            if tipo and (not isinstance(valor, TIPOS[tipo]) or (isinstance(valor, bool) and tipo != "boolean")):
                raise ErrorHerramienta(f"«{p}» debe ser de tipo {tipo}")
            if "enum" in regla and valor not in regla["enum"]:
                raise ErrorHerramienta(f"«{p}» debe ser uno de: {', '.join(map(str, regla['enum']))}")

    def ejecutar(self, argumentos: dict[str, Any]) -> Any:
        self.validar(argumentos)
        return self.funcion(**argumentos)
