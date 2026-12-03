"""PassHunt: Cazador de Contraseñas.
Un juego de consola para poner a prueba contraseñas aleatorias.
Abre cofres y acumula puntos en cada ronda.
Autor: Alexander Viafara
"""

# Imports
from __future__ import annotations

import random
import string
from abc import ABC, abstractmethod
from collections import Counter

# Constantes
LONGITUD_MINIMA = 8
MAYUSCULAS = string.ascii_uppercase
MINUSCULAS = string.ascii_lowercase
DIGITOS = string.digits
ESPECIALES = "¿¡?=)(/¨*+-%&$#!"
ALFABETO = MAYUSCULAS + MINUSCULAS + DIGITOS + ESPECIALES
# Sin caracteres repetidos, la longitud máxima es el número de símbolos.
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

    def _motivos_de_estructura(self, valor: str) -> list[str]:
        """Comprueba longitud, unicidad y pertenencia al alfabeto."""
        motivos: list[str] = []

        # Regla: la contraseña debe alcanzar la longitud mínima.
        if len(valor) < LONGITUD_MINIMA:
            motivos.append(
                f"Debe tener al menos {LONGITUD_MINIMA} caracteres."
            )

        # Regla: todos los caracteres deben ser distintos.
        if len(set(valor)) != len(valor):
            motivos.append("No debe contener caracteres repetidos.")

        # Regla: cada carácter debe pertenecer al alfabeto permitido.
        if any(caracter not in ALFABETO for caracter in valor):
            motivos.append("Contiene caracteres fuera del alfabeto permitido.")

        return motivos

    def _motivos_de_categorias(self, valor: str) -> list[str]:
        """Comprueba que haya al menos un carácter de cada categoría."""
        # Cada pertenencia recorre la contraseña en tiempo O(n).
        requisitos = (
            # Regla: requiere una mayúscula del alfabeto permitido.
            (MAYUSCULAS, "Debe incluir al menos una mayúscula."),
            # Regla: requiere una minúscula del alfabeto permitido.
            (MINUSCULAS, "Debe incluir al menos una minúscula."),
            # Regla: requiere un dígito del alfabeto permitido.
            (DIGITOS, "Debe incluir al menos un dígito."),
            # Regla: requiere un carácter especial permitido.
            (ESPECIALES, "Debe incluir al menos un carácter especial."),
        )
        return [
            motivo
            for caracteres, motivo in requisitos
            if not any(caracter in caracteres for caracter in valor)
        ]

    def validar(self) -> None:
        """Comprueba todas las reglas de la contraseña en tiempo O(n)."""
        valor = self._obtener_valor()
        motivos = self._motivos_de_estructura(valor)
        motivos.extend(self._motivos_de_categorias(valor))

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


# Cofres
class Cofre(ABC):
    """Define la interfaz común de los cofres."""

    def __init__(self, nombre: str, puntos: int) -> None:
        self._nombre = nombre
        self._puntos = puntos

    @property
    def nombre(self) -> str:
        """Devuelve el nombre del cofre."""
        return self._nombre

    @property
    def puntos(self) -> int:
        """Devuelve los puntos del cofre."""
        return self._puntos

    @abstractmethod
    def abrir(self) -> str:
        """Abre el cofre y devuelve su mensaje."""

    def __str__(self) -> str:
        """Muestra el nombre y el puntaje con su signo."""
        return f"{self.nombre} ({self.puntos:+} pts)"

    @staticmethod
    def aleatorio(calidad: str) -> Cofre:
        """Selecciona un cofre según la calidad de la contraseña."""
        pesos_por_calidad: dict[str, tuple[int, int, int]] = {
            "basica": (70, 25, 5),
            "buena": (40, 40, 20),
            "excelente": (15, 40, 45),
        }
        pesos = pesos_por_calidad.get(calidad)
        if pesos is None:
            raise ValueError(
                f"Calidad desconocida: {calidad!r}. "
                "Debe ser basica, buena o excelente."
            )

        tipos_cofre = (CofreComun, CofreRaro, CofreLegendario)
        clase_cofre_elegida = random.choices(
            tipos_cofre,
            weights=pesos,
            k=1,
        )[0]
        return clase_cofre_elegida()


class CofreComun(Cofre):
    """Cofre común que otorga 10 puntos."""

    def __init__(self) -> None:
        super().__init__("Común", 10)

    def abrir(self) -> str:
        """Devuelve el mensaje de apertura del cofre común."""
        return "Abres el cofre común y ganas 10 puntos."


class CofreRaro(Cofre):
    """Cofre raro que otorga 25 puntos."""

    def __init__(self) -> None:
        super().__init__("Raro", 25)

    def abrir(self) -> str:
        """Devuelve el mensaje de apertura del cofre raro."""
        return "Abres el cofre raro y ganas 25 puntos."


class CofreLegendario(Cofre):
    """Cofre legendario que otorga 50 puntos."""

    def __init__(self) -> None:
        super().__init__("Legendario", 50)

    def abrir(self) -> str:
        """Devuelve el mensaje de apertura del cofre legendario."""
        return "Abres el cofre legendario y ganas 50 puntos."


class CofreMaldito(Cofre):
    """Cofre maldito que resta 20 puntos."""

    def __init__(self) -> None:
        super().__init__("Maldito", -20)

    def abrir(self) -> str:
        """Devuelve el mensaje de apertura del cofre maldito."""
        return "Abres el cofre maldito y pierdes 20 puntos."


# Juego
class JuegoCazador:
    """Gestiona el puntaje y las rondas del juego."""

    def __init__(self) -> None:
        self._puntaje = 0
        self._rondas = 0
        self._conteo_cofres: Counter[str] = Counter()

    @property
    def puntaje(self) -> int:
        """Devuelve el puntaje acumulado."""
        return self._puntaje

    @property
    def rondas(self) -> int:
        """Devuelve la cantidad de rondas completadas."""
        return self._rondas

    @property
    def conteo_cofres(self) -> Counter[str]:
        """Devuelve una copia del conteo de cofres abiertos."""
        return self._conteo_cofres.copy()

    def _pedir_longitud(self) -> int:
        """Solicita y valida la longitud de la contraseña."""
        texto = input("Ingresa la longitud de la contraseña: ")
        try:
            longitud = int(texto)
        except ValueError as error:
            raise EntradaNoNumericaError(texto) from error

        Contraseña.validar_longitud(longitud)
        return longitud

    def jugar_ronda(self) -> None:
        """Juega una ronda y actualiza el estado al abrir un cofre."""
        longitud = self._pedir_longitud()
        contrasena = Contraseña.generar(longitud)
        print(f"Contraseña: {contrasena}")

        try:
            contrasena.validar()
            cofre: Cofre = Cofre.aleatorio(contrasena.calidad)
        except ContrasenaInvalidaError as error:
            print("Contraseña inválida:")
            for motivo in error.motivos:
                print(f"- {motivo}")
            cofre = CofreMaldito()

        print(cofre.abrir())
        self._puntaje += cofre.puntos
        self._rondas += 1
        self._conteo_cofres[cofre.nombre] += 1

        print(f"Tipo de cofre: {cofre.nombre}")
        print(f"Puntos de la ronda: {cofre.puntos:+}")
        print(f"Puntaje acumulado: {self._puntaje}")

    def _preguntar_continuar(self) -> bool:
        """Pregunta si se debe jugar otra ronda."""
        while True:
            respuesta = input("¿Deseas continuar? (s/n) ").strip().lower()
            if respuesta in ("s", "si", "sí"):
                return True
            if respuesta in ("n", "no"):
                return False
            print("Respuesta no válida. Escribe s, si, sí, n o no.")

    def _mostrar_bienvenida(self) -> None:
        """Presenta el juego y sus reglas principales."""
        print("Bienvenido a PassHunt: Cazador de Contraseñas.")
        print(
            "Elige una longitud de al menos 8 caracteres. "
            "La contraseña debe incluir mayúscula, minúscula, dígito "
            "y carácter especial, sin repetir caracteres."
        )
        print(
            "Una contraseña válida abre un cofre con puntos; "
            "una inválida abre un cofre maldito."
        )

    def _ciclo_principal(self) -> None:
        """Repite rondas hasta que el jugador decida salir."""
        while True:
            try:
                self.jugar_ronda()
            except (
                LongitudInvalidaError,
                EntradaNoNumericaError,
            ) as error:
                print(error)
                continue

            if not self._preguntar_continuar():
                break

    def iniciar(self) -> None:
        """Ejecuta el juego y muestra el resumen final."""
        self._mostrar_bienvenida()
        try:
            self._ciclo_principal()
        except (KeyboardInterrupt, EOFError):
            print("\nSalida solicitada.")

        self._mostrar_resumen()

    def _mostrar_resumen(self) -> None:
        """Muestra las rondas, los cofres abiertos y el puntaje final."""
        print("\nResumen del juego")
        print(f"Rondas jugadas: {self._rondas}")
        print("Cofres abiertos por tipo:")
        if self._conteo_cofres:
            for nombre, cantidad in self._conteo_cofres.items():
                print(f"- {nombre}: {cantidad}")
        else:
            print("- Ninguno")
        print(f"Puntaje final: {self._puntaje}")


# Punto de entrada
def main() -> None:
    """Crea e inicia el juego."""
    juego = JuegoCazador()
    juego.iniciar()


if __name__ == "__main__":
    main()
