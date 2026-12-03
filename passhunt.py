"""PassHunt: Cazador de Contraseñas.
Un juego de consola para poner a prueba contraseñas aleatorias.
Abre cofres y acumula puntos en cada ronda.
Autor: [MI NOMBRE]
"""

# Imports
from __future__ import annotations

import random
import string

# Constantes
LONGITUD_MINIMA = 8
MAYUSCULAS = string.ascii_uppercase
MINUSCULAS = string.ascii_lowercase
DIGITOS = string.digits
ESPECIALES = "¿¡?=)(/¨*+-%&$#!"
ALFABETO = MAYUSCULAS + MINUSCULAS + DIGITOS + ESPECIALES
LONGITUD_MAXIMA = len(ALFABETO)


# Excepciones personalizadas
class JuegoError(Exception):
    """Error base del juego."""


class LongitudInvalidaError(JuegoError):
    """Error por una longitud fuera del rango permitido."""

    def __init__(self, longitud: int, minimo: int, maximo: int) -> None:
        super().__init__(
            f"La longitud {longitud} no es válida; debe estar entre "
            f"{minimo} y {maximo}."
        )


class EntradaNoNumericaError(JuegoError):
    """Error por una entrada que no es numérica."""

    def __init__(self, texto: str) -> None:
        super().__init__(f"La entrada «{texto}» no es un número válido.")


class ContrasenaInvalidaError(JuegoError):
    """Error por una contraseña que incumple requisitos."""

    def __init__(self, motivos: list[str]) -> None:
        self.motivos = motivos
        detalle = "; ".join(motivos)
        super().__init__(f"La contraseña no es válida: {detalle}")


# Clase Contraseña
class Contraseña:
    """Representa una contraseña."""

    def __init__(self, valor: str = "") -> None:
        self._valor = valor

    @property
    def valor(self) -> str:
        """Devuelve el valor de la contraseña."""
        return self._valor

    @staticmethod
    def validar_longitud(longitud: int) -> None:
        """Comprueba que la longitud esté dentro del rango permitido."""
        if (
            isinstance(longitud, bool)
            or not isinstance(longitud, int)
            or not LONGITUD_MINIMA <= longitud <= LONGITUD_MAXIMA
        ):
            raise LongitudInvalidaError(
                longitud,
                LONGITUD_MINIMA,
                LONGITUD_MAXIMA,
            )

    @classmethod
    def generar(cls, longitud: int) -> Contraseña:
        """Genera una contraseña aleatoria sin caracteres repetidos."""
        cls.validar_longitud(longitud)
        # SystemRandom usa una fuente segura del sistema; random.random()
        # no está diseñado para generar contraseñas seguras.
        # sample selecciona elementos sin reemplazo, por eso no los repite.
        valor = "".join(random.SystemRandom().sample(ALFABETO, longitud))
        return cls(valor)

    def __str__(self) -> str:
        """Devuelve la contraseña."""
        return self._valor

    def __len__(self) -> int:
        """Devuelve la longitud de la contraseña."""
        return len(self._valor)

    def __repr__(self) -> str:
        """Devuelve una representación inequívoca de la contraseña."""
        return f"{self.__class__.__name__}(valor={self._valor!r})"
