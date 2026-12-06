# ¿Basta la copia literal en los límites entre palabras? · 2026-12-06

**Estado: NEGATIVE para el modelo de copia literal ensayado; diagnóstico exploratorio.** Sin identificador EXP nuevo, traducción ni cambios a afirmaciones históricas. Extiende el [control sintético anterior](../2026-12-06-independent-synthetic-boundary.md): en lugar de elegir un generador que iguale una cifra de información mutua, se pregunta si la regla obtiene ganancia predictiva fuera del ajuste.

## Diseño

- Comparar la pérdida logarítmica (bits por frontera) del modelo sin carácter final, una mezcla del modelo base con copia exacta del último carácter EVA al siguiente inicial y un modelo que permite asociaciones arbitrarias entre ambos. Se buscó ganancia fuera del ajuste y recuperación de una inyección conocida; no existía prerregistro externo. Se registran los cuatro resultados.
- P0, palabras adyacentes ASCII dentro de cada línea; punto y coma separadores. Se eliminan marcas de párrafo; ilustraciones, comentarios insertos y lecturas no ASCII bloquean la adyacencia. No cruza líneas. El carácter EVA no siempre representa un glifo.
- Hash determinista del número de folio: caras y pliegues con el mismo número permanecen juntos; el 25 % de hashes posibles se asigna a prueba. Los folios fueron excluidos del ajuste de este análisis, no necesariamente de trabajos anteriores. No se agrupa por bifolio ni cuaderno.
- El modelo base suaviza por posición y longitudes (topadas en 10 caracteres), con backoff. El modelo libre añade el carácter final con fuerza de suavizado fija 20. La mezcla de copia se ajusta solo en entrenamiento, en la rejilla 0–0,5 de paso 0,001. Controles de texto artificial sin mensaje con copia 0 y 0,10. Semilla del generador: 2706; bootstrap de 4000 remuestreos agrupados por número de folio: 20261206.

## Resultados

| Entrada | Fronteras de prueba | q ajustado | Ganancia copia, bits | Ganancia modelo libre, bits |
|---|---:|---:|---:|---:|
| EVA ZL3b | 10 097 | 0 | 0 | 0,0769 |
| EVA IT2a | 10 456 | 0 | 0 | 0,0680 |
| Sintético sin copia | 7 175 | 0,006 | 0,0002 | −0,0527 |
| Sintético con copia al 10 % | 7 175 | 0,102 | 0,0451 | −0,0203 |

En los 27 folios de prueba hubo 210 frente a 333,72 coincidencias esperadas por el modelo base en ZL3b y 223 frente a 337,99 en IT2a. Las dos transcripciones son del mismo manuscrito, no réplicas independientes. Los intervalos descriptivos para la ganancia del modelo libre fueron [0,0537; 0,0997] y [0,0440; 0,0911] bits respectivamente, asumiendo número de folio como unidad de remuestreo.

**Interpretación:** el modelo de copia exacta con una tasa constante no explica la ganancia bajo este filtro, aunque recupera la inyección artificial (10,2 % frente a 10 %). La asociación general puede ser gráfica, posicional, lingüística o generativa. No identifica un idioma, no excluye otros tipos de copia ni asigna significado. El control de copia se construyó sin datos Voynich; no se igualaron al manuscrito el alfabeto, distribución de palabras, número de líneas, ni perfiles de caracteres. Que el modelo libre pierda en el sintético no contradice el control positivo: este impone solo la regla de copia, y la alternativa libre estima más parámetros sin imponerla.

## Reproducción y autoauditoría

Desde la raíz, Python 3.12.16 sin dependencias externas:

```sh
python research/2026-12-06-boundary-copy-holdout/boundary_copy_holdout.py --controls data/transcriptions/eva_zl3b.txt data/transcriptions/eva_it2a.txt
```

Base: `b7bdeb61de10772fbfd497e9ab7192cb2870e5bd`. Formato de origen [IVTFF](https://www.voynich.nu/transcr.html). SHA-256:

- ZL3b: `bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc`
- IT2a: `7f27a8b0feed8f6de0a99900df6bf912dd1d295c38e5f830bac8b41c3f536fb5`
- Script: `d47df58704efda36ae7f4c61f24b6cac3450ac80656c61af028136d6d4e82447`

La calibración de q usa solo entrenamiento; no se calibró el sintético para igualar una métrica Voynich. Las exclusiones pueden omitir fronteras o romper unidades compuestas: no extrapolar al manuscrito entero. No hubo auditoría de la CI ni revisión independiente. El siguiente paso es agrupar por unidad física y comparar los mismos criterios con un cifrado reversible conocido, como [Naibbe](https://doi.org/10.1080/01611194.2025.2566408), más controles sin mensaje de composición comparable.
