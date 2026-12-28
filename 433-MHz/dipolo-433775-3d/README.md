# Dipolo 433,775 MHz impreso en 3D

Dipolo vertical de media onda para APRS LoRa en 433,775 MHz. El cuerpo se imprime en PETG, los brazos son de varilla de aluminio macizo de 4 mm y se sujeta a un mástil de 50 mm con dos abrazaderas de acero inoxidable.

![Conjunto](imagenes/conjunto.png)

> **Estado: diseño sin construir ni medir todavía.** La resonancia y la ROE son estimaciones de cálculo. No se han probado la resistencia al viento, la estanqueidad ni el agarre de los tornillos en el PETG.

## Características

| | |
|---|---|
| Frecuencia | 433,775 MHz (se ajusta recortando las varillas) |
| Potencia máxima | 10 W |
| Largo de punta a punta | 330 mm antes de ajustar |
| Varilla a eje del mástil | 188 mm (0,27 λ) |
| Mástil | 50 mm de diámetro, metálico o no |
| Cable | RG-58, 50 ohm |
| Impresión | PETG, unos 115 g, sin soportes, cama de 220 x 220 mm |

## Archivos

| Archivo | Contenido |
|---|---|
| `stl/dipolo-433-todo-junto.stl` | Cuerpo, tapa y dos puntas en una sola cama (196 x 190 mm) |
| `stl/cuerpo.stl` | Cuerpo, 1 unidad |
| `stl/tapa.stl` | Tapa, 1 unidad |
| `stl/punta-imprimir-2.stl` | Punta, 2 unidades |
| `modelo/` | Modelo paramétrico en texto (formato Partdown) |
| `simulacion/` | Cálculo NEC2 del efecto de un mástil metálico (Python, PyNEC) |

![Piezas](imagenes/piezas.png)

## Materiales

- PETG, unos 115 g. Ni negro ni con carbono.
- 1 varilla de aluminio macizo de 4 mm y 1 m: dos trozos de 157 mm.
- 2 bornes de latón de una clema de **6 mm²**. En las de 2,5 mm² la varilla de 4 mm no entra.
- 8 tornillos autorroscantes para plástico de 3 x 12 mm, cabeza alomada, inox A2.
- 2 abrazaderas sinfín inox W4, de 50 a 70 mm, banda de 12 mm.
- 2 ferritas tubulares de 14,3 x 6,35 x 28,6 mm, material 43 o 61.
- Latiguillo RG-58 con el conector de tu radio.
- Silicona neutra (no acética), epoxi para plástico y estaño con núcleo de resina.
- Bridas negras para exterior.
- Descargador coaxial de 50 ohm con toma de tierra.

## Impresión

Capa de 0,2 mm, boquilla de 0,4 mm, 4 paredes y 40 % de relleno. Sin soportes. Brim de 5 mm en las puntas. No cambies la escala.

**Mide los bornes y las ferritas antes de imprimir.** El hueco admite bornes de hasta 8,5 mm de ancho, 18 mm de largo y 11 mm de alto con tornillos, y ferritas de hasta 15 mm de diámetro.

## Montaje

1. Mete las dos ferritas en el cable y pela el extremo: 25 mm de funda y 7 mm de hilo central.
2. Quita los tornillos de los bornes, lija el latón y suelda el hilo central a uno y la malla al otro. **Hazlo fuera del cuerpo:** el calor deforma el plástico. No tapes el agujero de la varilla.
3. Con los bornes fríos, vuelve a poner sus tornillos y colócalos en el cuerpo: hilo central arriba, malla abajo. El cable sale por debajo.
4. Lija 20 mm del extremo interior de cada varilla, métela unos 17 mm en su borne y aprieta los dos tornillos. Las varillas no deben tocarse entre sí.
5. Comprueba con el multímetro: pin central con la varilla de arriba, malla con la de abajo, y sin continuidad entre las dos.
6. Atornilla la tapa a mano, directamente al PETG. Para en cuanto la cabeza toque la tapa.
7. Ajusta la ROE (siguiente apartado).
8. Abre, cubre de silicona las soldaduras, los bornes y la punta pelada del cable. Deja libres los desagües.
9. Cierra con un cordón fino de silicona arriba y a los lados, llena la cubeta de la varilla superior y pega las puntas con epoxi. Deja curar un día.

## Ajuste

Mide con un analizador (NanoVNA) con la antena **ya montada en su mástil**, las puntas puestas y calibrando en el extremo del cable. Si el mínimo de ROE cae por debajo de 433,775 MHz, lima 0,5 mm de cada varilla y repite. Cada milímetro en las dos sube unos 2,6 MHz. Junto a un mástil metálico puede que haya que quitar unos 7 mm de cada una.

## Efecto de un mástil metálico

Simulación NEC2 en espacio libre, sin plástico ni cable, reajustando el largo en cada caso:

| Distancia al eje | ROE | Delante | Lados | Detrás |
|---|---|---|---|---|
| Sin mástil | 1,4 | 2,1 dBi | 2,1 dBi | 2,1 dBi |
| 60 mm | 2,7 | 6,3 dBi | 1,2 dBi | -2,2 dBi |
| 100 mm | 1,2 | 5,8 dBi | 1,4 dBi | -3,0 dBi |
| **188 mm** | **1,6** | **4,5 dBi** | **2,3 dBi** | **-2,9 dBi** |
| 300 mm | 1,6 | 0,2 dBi | 4,0 dBi | -1,4 dBi |

El mástil hace de reflector: orienta el brazo hacia la zona que más interese.

## Seguridad

- **Líneas eléctricas:** suma la altura del soporte, el mástil y la antena. Cualquier cable eléctrico debe quedar al menos al doble de esa altura. Un contacto puede matar.
- No la montes solo, ni con viento o tormenta. En un tejado, usa protección anticaída.
- Un electricista debe unir a la misma tierra el mástil y la malla, con el descargador antes de que el cable entre en casa. Esto no protege de un rayo directo.
- 10 W como máximo. Nadie a menos de 1,5 m al transmitir.
- Déjala a más de 2,2 m del suelo o fuera del paso.
- Reaprieta las abrazaderas a los pocos días y revisa el sello de silicona cada año.
- Pide a alguien cualificado que revise el diseño antes de instalarla.
- Respeta la normativa de radio de tu país.

## Licencia

[CC BY 4.0](LICENSE.md): úsalo y modifícalo libremente, mencionando el origen (miguelleonmanzano y el enlace a esta carpeta). Se aplica solo a esta carpeta.
