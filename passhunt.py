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

    def _obtener_valor(self) -> str:
        """Obtiene el valor o informa si no es texto."""
        if not isinstance(self._valor, str):
            raise ContrasenaInvalidaError(
                ["El valor de la contraseña debe ser texto."]
            )
        return self._valor

    @property
    def valor(self) -> str:
        """Devuelve el valor de la contraseña."""
        return self._obtener_valor()

    @property
    def calidad(self) -> str:
        """Clasifica la calidad según la longitud."""
        longitud = len(self._obtener_valor())
        if longitud < 12:
            return "basica"
        if longitud < 16:
            return "buena"
        return "excelente"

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

    def validar(self) -> None:
        """Comprueba todas las reglas de la contraseña."""
        valor = self._obtener_valor()
        motivos: list[str] = []

        # Complejidad O(n): las comprobaciones recorren la cadena un número
        # constante de veces, con búsquedas de conjuntos en tiempo promedio O(1).
        # Regla: la contraseña debe alcanzar la longitud mínima.
        if len(valor) < LONGITUD_MINIMA:
            motivos.append(
                f"Debe tener al menos {LONGITUD_MINIMA} caracteres."
            )

        # Regla: debe contener al menos una mayúscula del alfabeto permitido.
        if not any(caracter in MAYUSCULAS for caracter in valor):
            motivos.append("Debe incluir al menos una mayúscula.")

        # Regla: debe contener al menos una minúscula del alfabeto permitido.
        if not any(caracter in MINUSCULAS for caracter in valor):
            motivos.append("Debe incluir al menos una minúscula.")

        # Regla: debe contener al menos un dígito del alfabeto permitido.
        if not any(caracter in DIGITOS for caracter in valor):
            motivos.append("Debe incluir al menos un dígito.")

        # Regla: debe contener al menos un carácter especial permitido.
        if not any(caracter in ESPECIALES for caracter in valor):
            motivos.append("Debe incluir al menos un carácter especial.")

        # Regla: todos los caracteres deben ser distintos.
        if len(set(valor)) != len(valor):
            motivos.append("No debe contener caracteres repetidos.")

        # Regla: cada carácter debe pertenecer al alfabeto permitido.
        if any(caracter not in ALFABETO for caracter in valor):
            motivos.append("Contiene caracteres fuera del alfabeto permitido.")

        if motivos:
            raise ContrasenaInvalidaError(motivos)

    def es_valida(self) -> bool:
        """Indica si la contraseña cumple todas las reglas."""
        try:
            self.validar()
        except ContrasenaInvalidaError:
            return False
        return True

    def __str__(self) -> str:
        """Devuelve la contraseña."""
        return self._obtener_valor()

    def __len__(self) -> int:
        """Devuelve la longitud de la contraseña."""
        return len(self._obtener_valor())

    def __repr__(self) -> str:
        """Devuelve una representación inequívoca de la contraseña."""
        valor = self._obtener_valor()
        return f"{self.__class__.__name__}(valor={valor!r})"
