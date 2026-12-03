"""PassHunt: Cazador de Contraseñas.
Un juego de consola para poner a prueba contraseñas aleatorias.
Abre cofres y acumula puntos en cada ronda.
Autor: [MI NOMBRE]
"""

# Imports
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
