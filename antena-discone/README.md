# Antena discone con varillas de aluminio

Antena de banda ancha hecha con varillas de aluminio y piezas impresas en 3D: un disco superior horizontal y un cono inferior sobre el mástil.

<img src="imagenes/antena-montada.jpg" alt="Discone montada en su mástil" width="420">

## Medidas

| Parte | Varillas |
|---|---|
| Disco superior | 8 varillas de 33 cm |
| Cono inferior | 8 varillas de 1 m |

Las piezas impresas tienen 8 huecos para el disco y otros 8 para el cono.

## Medida con NanoVNA

![ROE y resistencia entre 300 MHz y 1 GHz](imagenes/medida-nanovna.jpg)

Barrido de 300 MHz a 1 GHz, con 101 puntos. En amarillo, la ROE (0,5 por división); en azul, la parte resistiva (25 ohm por división).

| Frecuencia | ROE | Origen del dato |
|---|---|---|
| 636 MHz | 1,24 (43,2 ohm) | Marcador del equipo |
| 300-480 MHz | Entre 1,1 y 2,4 | Leído en la gráfica, aproximado |
| 433 MHz | Alrededor de 2 | Leído en la gráfica, aproximado |
| 600 MHz-1 GHz | Hasta 1,5 aprox. | Leído en la gráfica, aproximado |

- El rizado regular de la curva es típico de medir a través de un cable. Si las pérdidas del cable no están descontadas, la ROE en la antena será algo mayor que la mostrada.
- No hay medidas por debajo de 300 MHz.

## Piezas impresas

Los STL están pendientes de añadir en la carpeta `stl`.
