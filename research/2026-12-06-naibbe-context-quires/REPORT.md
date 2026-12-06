# Naibbe contextual: cuatro cuadernos reservados · 2026-12-06

**Piloto exploratorio, negativo para el ajuste simultáneo de los dos indicadores en la rejilla ensayada.** No es un descifrado ni excluye los cifrados contextuales. Sigue al [contraste no contextual](../2026-12-06-boundary-comparator/REPORT.md), adaptando la idea de elegir entre sustitutos de [PROJECT ZERO1, capítulos 33–34](https://project-zero1.com/voynich/en.html), sin reproducir sus tres hábitos ni copiar su implementación.

## Prueba

Ajuste exclusivo con 14 242 fronteras P0 de ZL3b fuera de B, F, Q y T (cuadernos según el campo IVTFF `$Q`). Se apartaron juntos todos los loci de los cuatro cuadernos y luego se evaluaron ZL3b e IT2a con el mismo ajuste. Guardados fuera de este ajuste no significa que nunca se hayan estudiado. Se usan glifos EVA compuestos (ch, sh, cth, ckh, cph, cfh); punto como separación, coma/lecturas dudosas/ilustraciones como barreras, sin unir líneas. El modelo suaviza por posición en la línea y longitudes de ambas palabras; la mejora es log2(P contextual / P base).

La variante genera un sustituto por bloque de uno o dos caracteres del Dante segmentado de Greshko. Pondera sustitutos admisibles de las tablas con pesos del mazo de 52 cartas, como extracciones **con reemplazo**; para bigramas se descartan colisiones con unigramas. No se suprimen espacios. La regla contextual multiplica el peso por 2^(β × mejora), condicionado a inicio/longitud del candidato y final/longitud de la palabra anterior. Cada hueco textual reinicia el estado. Se prueban β=0, 1, 3 con el modelo completo y β=1 con modelo ajustado sin fronteras q-iniciales. No se optimiza β en los cuadernos de prueba. Dos ventanas sin solapamiento de un mismo Dante segmentado (desplazamientos 0 y 18 000 bloques) y tres semillas (19, 2706 y 20261206) por plantilla y variante.

Se calcula (a) mejora predictiva con el modelo ajustado fuera de estos cuadernos y (b) información mutua de frontera menos la media de 39 permutaciones de iniciales en grupos de página, posición y longitudes (semilla 27451). Los dos indicadores de la tabla excluyen q inicial y conservan repeticiones exactas. El segundo no se usa como función de elección del generador. El primero sí se parece al objetivo del generador y no constituye una comprobación independiente de este.

## Resultados en cuatro cuadernos

Las celdas simuladas dan mínimos y máximos de seis combinaciones, no intervalos estadísticos. Bits por frontera en las dos métricas.

| Variante | Ganancia ZL3b | MI extra ZL3b | Ganancia IT2a | MI extra IT2a |
|---|---:|---:|---:|---:|
| Manuscrito | 0,01908 | 0,11432 | 0,01948 | 0,13349 |
| Sin contexto | −0,1970 a −0,1798 | 0,00245–0,00466 | −0,1928 a −0,1810 | 0,00269–0,00687 |
| Contexto β=1 | 0,0286–0,0381 | 0,02084–0,02729 | 0,0301–0,0418 | 0,02083–0,02782 |
| Contexto β=3 | 0,2851–0,2951 | 0,11453–0,13438 | 0,2810–0,2961 | 0,10821–0,12898 |
| Contexto β=1 ajustado sin q | 0,0149–0,0181 | 0,01590–0,02067 | 0,0116–0,0241 | 0,01351–0,02238 |

**Interpretación:** el cifrado contextual fuerte se aproxima a la dependencia medida por las permutaciones, sin sacrificar la recuperación en el material de control; a la vez exagera más de un orden de magnitud la ganancia con el predictor en los cuadernos reservados. La variante que se acerca a esa ganancia queda corta en la otra medida. Ninguna de las probadas reproduce ambas simultáneamente. En todos los casos, el inversor enumerativo recuperó de forma única entre el 99,01 % y el 99,34 % de los bloques de control; en los demás el original estaba entre los candidatos, sin ausencias. No es recuperación del espaciado natural, ni se ha aplicado el decodificador de Greshko a estas nuevas salidas.

## Reproducción y autoauditoría

Se necesitan los mismos blobs de [ZL3b, IT2a, tablas y Dante](../2026-12-06-boundary-comparator/REPORT.md#reproducción). Python 3.12.16, sin dependencias externas:

```sh
python run.py ZL3b.txt IT2a.txt tables.csv dante.txt > result.json
```

La salida archivada se compactó sin cambiar valores. Script SHA-256 `24012ee12e37b5de80510cb6cc708121ea1bcdaacbc7a3ad9f6d7b44d293f162`. Se incluye la métrica con q y los tamaños de las muestras en el JSON. Fuente del cifrado: Michael A. Greshko, [The Naibbe cipher, Cryptologia](https://doi.org/10.1080/01611194.2025.2566408); [licencia upstream](https://github.com/greshko/naibbe-cipher/blob/5145f526b52741a6dca14201147f687e62c7162e/LICENSE). No se redistribuyen tablas ni corpus.

El modelo contextual usa información del Voynich por diseño; el resultado es condicional al ajuste, geometría, filtro, pesos y rango probado. Ajustar en una transcripción y comprobar en ambas no crea dos manuscritos independientes. No se igualaron las distribuciones marginales de glifos ni las longitudes de las palabras, ni se exploraron todas las fuerzas o funciones contextuales. Los controles y su orden se interpretan con restricciones: la variante sin contexto debe mostrar poco exceso de MI y lo hizo; la fuerte puede superar una métrica al optimizar una señal relacionada y, en efecto, sobrepasa mucho la ganancia. Eso es evidencia de desacuerdo entre medidas, no de superioridad general. No se ejecutó CI del proyecto ni se asignó EXP.

Siguiente decisión: con nuevos cuadernos de evaluación y textos latinos además de italianos, especificar tolerancias para ambos indicadores antes de ajustar variantes. Exigir recuperación de texto y probar también una predicción no utilizada para elegir sustitutos (composición de línea o dependencia con la línea superior). No avanzar hacia supuestas lecturas si el control no permite separar estas explicaciones.
