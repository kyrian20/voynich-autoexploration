# Protocolo propuesto: comparación de tres mecanismos generativos en holdout físico

Fecha: 2026-12-30  
Estado: **PROTOCOL DRAFT — NO EXPERIMENTO EJECUTADO; NO RESULTADOS**  
Rama: `protocol/three-mechanism-heldout-2026-12-30`  
No se asigna ID EXP: la numeración global sigue bloqueada por reconciliación.

## 1. Pregunta falsable

¿Puede una misma evaluación predictiva, con los parámetros congelados antes de abrir el conjunto de prueba, distinguir entre:

1. **Modelo lingüístico:** secuencias generadas por un modelo de lengua natural (latín e italiano como candidatos separados, no mezclados).
2. **Modelo de copia-transformación:** secuencias producidas por copia exacta o por una edición local de un tramo copiado.
3. **Modelo cifrado:** texto natural transformado por el cifrador Naibbe de referencia, con su estado y canal de espacios modelados explícitamente.

La comparación no pregunta si un modelo puede imitar frecuencias conocidas. Pregunta cuál predice mejor material físico reservado que no intervino en ajuste ni selección.

## 2. Estado de los datos y limitación de independencia

### Manuscrito

- Transcripción primaria: `data/transcriptions/eva_zl3b.txt`, SHA-256 fijado por el manifiesto prospectivo v2: `bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc`.
- Sensibilidad de lectura: `data/transcriptions/eva_it2a.txt`, SHA-256 fijado: `7f27a8b0feed8f6de0a99900df6bf912dd1d295c38e5f830bac8b41c3f536fb5`.
- Manifiesto: `research/decipherment/2026-10-23-prospective-leaf-holdout/manifest-v2.json`.
- Unidad indivisible: hoja física; recto, verso y paneles permanecen en el mismo grupo.
- Asignación bloqueada: 68 hojas train, 16 development, 18 test (102 hojas compartidas).

**Advertencia crítica:** el manifiesto declara expresamente que no es un holdout históricamente virgen. La investigación anterior ya examinó parte de estos folios. La partición solo evita que este protocolo vuelva a usar las hojas de test para entrenar o seleccionar parámetros. No se podrá describir como validación histórica independiente.

ZL3b e IT2a son dos transcripciones del mismo manuscrito: IT2a es una sensibilidad de transcripción, no una réplica independiente. La evaluación primaria se realiza una sola vez en ZL3b; IT2a solo comprueba robustez de lectura con la misma asignación física.

### Controles naturales

Solo se admitirán corpus cuya identidad de obra, idioma, edición/revisión, licencia y SHA-256 hayan sido verificados. El overlay `research/CORPUS_IDENTITY_REVIEW.json` excluye de nuevos baselines el supuesto corpus árabe que contiene *Drum-Taps*, el supuesto corpus latino que contiene una traducción inglesa de César, el archivo vacío Cicero/Caesar y otros casos mal identificados o bilingües sin filtro auditado.

Mínimo antes de ejecución:
- Dos obras independientes por lengua candidata.
- Separación por obra/autor entre ajuste y prueba; no dividir líneas aleatorias de una misma obra y llamarlo independencia.
- No usar traducciones inglesas como latín ni textos bilingües sin extracción validada.
- Si no hay dos obras con procedencia y licencia verificadas, el brazo lingüístico correspondiente queda **BLOCKED**, no se sustituye por una fuente improvisada.

### Control Naibbe

Usar exclusivamente la implementación fijada en el proyecto: upstream `5145f526b52741a6dca14201147f687e62c7162e`, contexto `aaf31b50f549b7f987a9c20e24f420c4656b7432`. La revisión de fuente, tablas y estado del cifrador debe preceder a cualquier generación. No modificar la implementación para mejorar el ajuste al manuscrito.

## 3. Representación común y barreras

- Congelar parser IVTFF/EVA, normalización, política de ligaduras, incertidumbres, caracteres opacos, tags y límites de línea.
- No concatenar a través de línea, párrafo, folio, panel ni barrera de anotación.
- Publicar cobertura, exclusiones y hashes antes de modelar.
- Medir por separado: predicción de glifos, predicción de tokens y predicción de límites. Una mejora de letras no equivale a recuperación de palabras.
- Los símbolos EVA son etiquetas de transcripción, no se presuponen letras de una lengua concreta.

## 4. Los tres brazos

### A. Lenguaje natural

Entrenar modelos de caracteres y de tokens por separado para latín e italiano. El vocabulario, suavizado y orden se eligen solo con corpus de entrenamiento y desarrollo natural. La aplicación a Voynich debe declarar previamente la correspondencia de alfabeto/símbolos; no se permite aprender una tabla de sustitución usando las hojas de test.

El control positivo es predecir obras no vistas de la misma lengua. Si el modelo no generaliza entre obras naturales, su resultado Voynich no es interpretable.

### B. Copia-transformación

Implementar un modelo probabilístico de siguiente segmento con:
- copia exacta;
- una inserción, eliminación o sustitución contigua;
- posición de edición explícita;
- límites de línea y segmento respetados;
- complejidad penalizada para evitar que un catálogo de reglas memorice tokens.

Descubrir reglas solo en train. Elegir suavizado, ventanas y orden del fondo solo en development. No se permite usar reglas seleccionadas por el preprint de Chunaev como si fueran predicciones independientes: se pueden reproducir como benchmark externo, pero deben etiquetarse como hipótesis previas.

El score explicativo de Chunaev no es una verosimilitud predictiva normalizada. No se comparará directamente con bits por carácter. Si no se puede implementar un predictor probabilístico válido, este brazo solo se reportará como diagnóstico separado y no participará en el ranking principal.

### C. Cifrado Naibbe

Generar ciphertext con el código fijado y un modelo lingüístico entrenado en obras naturales independientes. Modelar explícitamente:
- estado/mazo del cifrador;
- transformaciones de glifos;
- inserción y eliminación de espacios;
- reinicios por línea, si la implementación los establece.

Para comparar log-loss en Voynich se necesita una probabilidad predictiva marginal del ciphertext, integrando sobre los textos claros y estados posibles. Una decodificación MAP o el mejor plaintext candidato no es una probabilidad marginal y no basta. Si el cómputo exacto o una aproximación validada (p. ej. particle filter con diagnóstico de degeneración) no está disponible, el brazo Naibbe queda **BLOCKED_FOR_PRIMARY_SCORE** y solo se informa su rendimiento en ciphertext sintético conocido.

No se estimarán a posteriori tasas de ruido mirando el conjunto de test.

## 5. Evaluación primaria

Endpoint primario: log-loss predictiva en bits por glifo, calculada sobre la misma secuencia y las mismas barreras, con probabilidades normalizadas y marginalizadas cuando corresponda.

- Predicciones para las 18 hojas de test se guardan y hashean antes de que el evaluador lea el texto de esas hojas.
- El evaluador independiente compara predicciones congeladas con la transcripción reservada.
- Intervalos por bootstrap agrupado por hoja física, no por token.
- Reportar cobertura, calibración, pérdida por hoja y pérdida agregada.
- La comparación primaria se realiza entre brazos que satisfagan el contrato probabilístico. No rellenar huecos con scores incompatibles.

Endpoints secundarios, siempre separados:
1. error de glifo;
2. F1 de límites de palabra;
3. F1 de extensión de palabra;
4. sensibilidad a segmentación y ligaduras;
5. perturbaciones de orden con límites preservados.

## 6. Nulos y controles obligatorios

Para cada brazo:
- permutación de tokens dentro de barreras permitidas;
- barajado de líneas/bloques sin cruzar folios;
- surrogate de Markov de tokens;
- control de copia exacta sin edición;
- control de edición aleatoria con el mismo presupuesto de operaciones.

El pipeline debe demostrar que:
- el brazo lingüístico gana en obras naturales no vistas;
- el brazo Naibbe recupera ciphertext sintético generado con la implementación fijada;
- el brazo copy-transform recupera secuencias sintéticas generadas con reglas conocidas;
- ningún brazo obtiene puntuación artificialmente buena al romper límites o filtrar información del test.

## 7. Regla de decisión previa

No se declarará ganador por un p-valor aislado ni por un rasgo local.

Un mecanismo solo será **favorecido provisionalmente** si:
1. pasa sus controles positivos y negativos;
2. mejora la pérdida predictiva frente a los otros brazos elegibles en test físico, con IC bootstrap por hoja que excluya cero para la diferencia pareada;
3. mantiene la dirección del efecto bajo la vista IT2a y las políticas de segmentación predeclaradas;
4. no depende de parámetros elegidos tras observar test;
5. no muestra una mejora equivalente en controles nulos.

Si los intervalos se solapan con cero, el resultado es **INCONCLUSIVE**. Si falta un brazo válido, no se publicará una clasificación de los tres mecanismos.

Incluso un ganador predictivo no descifra el manuscrito. Para afirmar traducción se requerirá una clave o ancla externa verificable y predicciones semánticas coherentes, congeladas antes de consultar evidencia independiente.

## 8. Secuencia de ejecución

1. Auditar el manifiesto v2, sus hashes y el solapamiento con análisis históricos; documentar qué hojas han sido expuestas.
2. Congelar el parser y generar un manifiesto de cobertura que preserve la unidad física.
3. Verificar identidad/licencia/revisión/hash de dos obras independientes por lengua candidata.
4. Implementar los tres brazos y sus controles sintéticos; separar entrenamiento, calibración y evaluación en procesos distintos.
5. Validar todos los controles positivos/negativos antes de abrir test.
6. Congelar commit, parámetros, semillas, predicciones y hashes.
7. Ejecutar una única evaluación de test y archivar resultados, errores y predicciones.
8. No reutilizar ese test para corregir reglas. Una nueva hipótesis necesita nueva evidencia no consultada o una nueva transcripción independiente.

## 9. Bloqueos actuales

- No se ha verificado todavía que las 18 hojas de test estén libres de exposición histórica a cada hipótesis concreta.
- La auditoría de identidad de corpus ha encontrado fuentes mal rotuladas; faltan dos obras independientes por idioma con licencias y revisiones confirmadas.
- La puntuación copy-transform publicada no es una log-verosimilitud normalizada.
- La marginalización del cifrado Naibbe sobre texto claro y estado debe implementarse y validarse; los pilotos inversos existentes no resuelven este requisito.
- El pipeline no ha ejecutado este protocolo.

**Estado final:** propuesta falsable y bloqueada para ejecución científica hasta resolver los puntos anteriores. Ningún resultado se ha añadido al registro EXP y no se afirma ningún avance de desciframiento.
