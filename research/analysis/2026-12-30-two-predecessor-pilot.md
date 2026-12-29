# Predictor de dos antecedentes: piloto exploratorio (2026-12-30)

## Pregunta
¿La identidad conjunta de los dos tokens anteriores aporta información predictiva adicional sobre el siguiente token, más allá de un modelo que ya conoce el borde, la longitud y la identidad del token inmediatamente anterior?

## Datos y partición
Se reutilizó el conjunto congelado `inputs.json` producido por GitHub Actions run [52637505610](https://github.com/kyrian20/voynich-autoexploration/actions/runs/52637505610), SHA-256 `c069548868854c29d294efbc3da891a0f5cf7c62878786be78fa13ce5ba5225d`. Se evaluaron ZL3b_split e IT2a_split y los controles Latin_Caesar_218 e Italian_Dante_1012. Grupos separados mediante SHA-256: train módulo 5 = 2/3/4, desarrollo = 1, test = 0. Se limitó vocabulario a los 2.000 tipos más frecuentes más UNK.

## Modelo
Cuatro niveles predictivos: U unigramas; E borde (primer/último carácter) y longitud del token previo; W identidad del token previo; P identidad conjunta de los dos tokens previos. Suavizado jerárquico `tau=20`, `alpha=0.1`. Los pesos de interpolación se eligieron secuencialmente solo en desarrollo, entre [0, 0.01, 0.025, 0.05, 0.1, 0.25, 0.5, 1]. Pérdida logarítmica en bits por transición. IC bootstrap percentil del 95% por grupos de test, 2.000 remuestreos, semilla 20261230.

## Resultados

| Corpus | Transiciones test | Ganancia P frente a W (bits/transición) | IC 95% |
|---|---:|---:|---:|
| ZL3b split | 4.927 | +0,00100 | −0,00104 a +0,00377 |
| IT2a split | 4.848 | −0,00032 | −0,00192 a +0,00150 |
| César latino | 3.065 | +0,00855 | +0,00351 a +0,01344 |
| Dante italiano | 6.075 | +0,00034 | −0,00528 a +0,00588 |

La ganancia positiva significa que el modelo con dos antecedentes reduce la pérdida respecto al modelo con un antecedente. Los intervalos de ambas transcripciones Voynich incluyen cero; IT2a incluso muestra una diferencia puntual ligeramente negativa. César sí muestra mejora, mientras que Dante no.

## Interpretación
Este piloto **no encuentra evidencia de que la identidad conjunta de dos tokens anteriores mejore la predicción del siguiente token en estas vistas del Voynich**, bajo esta arquitectura y partición. Es una señal negativa informativa: el contexto léxico corto que sí ayuda en el control de César no produce una mejora reproducible en ZL3b/IT2a.

No implica que el Voynich carezca de sintaxis, memoria larga, semántica o estructura lingüística. ZL3b e IT2a son transcripciones del mismo manuscrito, no réplicas independientes; los folios de test ya habían participado en análisis previos; los corpus naturales son pequeños/heterogéneos y las particiones son exploratorias. El modelo solo prueba contexto de dos tokens previos, no un modelo generativo completo ni una descodificación.

## Reproducibilidad y estado
- Script: `research/analysis/2026-12-30-two-predecessor-pilot.py`
- Blob SHA del script versionado: `175c7bf27280de961ad0f332f869df474b9cf6ba`. El piloto numérico se ejecutó localmente con una implementación equivalente; el runner versionado añade semilla fija para bootstrap y acepta `--inputs` para consumir el artefacto congelado.
- ZIP de artefacto integrado del run #2002: SHA-256 `cc37b692a206433e342880b957124bed06664ca0d7a38222d1c3c7c2979507a6`.
- Esta ejecución del piloto fue local sobre el artefacto descargado; el runner se ha añadido al repositorio, pero aún no está integrado en GitHub Actions ni validado por CI. Para reproducirlo, descargar el artefacto `residual-order-integrated` del run #2002 y pasar la ruta de `inputs.json` mediante `--inputs`. No se asigna ID EXP nuevo por los conflictos de numeración abiertos.

## Siguiente prueba decisiva
Antes de ampliar el contexto o cambiar arquitectura, preparar un test realmente nuevo y congelado: separar folios físicos nunca usados en desarrollo/selección; incluir varias obras independientes de cada lengua de control; comparar modelo de dos antecedentes, modelo de caracteres, modelo de copia-transformación y controles de orden; fijar todas las decisiones en un protocolo previo y ejecutar una sola vez. Si el patrón Voynich vuelve a mostrar ganancia nula mientras los controles lingüísticos responden, quedará acotada la hipótesis de contexto léxico local, no la hipótesis de lenguaje en general.
