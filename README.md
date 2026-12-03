# PassHunt: Cazador de Contraseñas

Juego de consola en Python donde cada ronda genera una contraseña aleatoria y
el jugador intenta abrir cofres para acumular puntos.

## Requisitos

- Python 3.10 o posterior.
- No requiere dependencias externas; solo utiliza la biblioteca estándar.

## Ejecución

Desde la carpeta del proyecto, ejecuta:

```bash
python passhunt.py
```

## Cómo jugar

1. Elige una longitud entre 8 y 78 caracteres.
2. El juego genera una contraseña aleatoria sin caracteres repetidos. Para ser
   válida debe incluir al menos una mayúscula, una minúscula, un dígito y un
   carácter especial permitido.
3. Si la contraseña es válida, se abre un cofre al azar: Común (+10 puntos),
   Raro (+25) o Legendario (+50). Si no cumple las reglas, se abre un cofre
   Maldito (-20 puntos).
4. Elige si deseas continuar. Al salir, se muestra el resumen de rondas,
   cofres abiertos y puntaje final.

El puntaje acumulado puede ser negativo.
