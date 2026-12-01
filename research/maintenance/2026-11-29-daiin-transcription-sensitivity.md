# Sensibilidad foliar y entre transcripciones de la posición de `daiin`

- Fecha: 2026-11-29
- Estado: diagnóstico exploratorio reproducible; sin nuevo identificador EXP y sin afirmación de desciframiento.
- Objetivo: comprobar si el exceso de `daiin` al inicio de líneas de Currier B, observado en EXP-590, persiste al dar el mismo peso a cada folio y al cambiar entre tres transcripciones del mismo manuscrito.

## Pregunta y resultado esperado

Antes de ejecutar el cálculo se fijó esta pregunta: ¿el residuo de inicios de línea en B sigue siendo positivo en ZL3a e IT2a, además de ZL3b, usando los mismos folios físicos disponibles en las tres vistas? Si el patrón dependiera de una lectura concreta de ZL3b, se esperaba que la estimación de otra transcripción se redujera hacia cero o cambiara de signo. Si se mantenía, eso respaldaría sensibilidad baja a la elección de transcripción, sin identificar el mecanismo del patrón.

Este diagnóstico hereda la selección exploratoria previa de `daiin`; no es una prueba confirmatoria preregistrada.

## Método

Se aplicó la política de tokenización declarada por EXP-590 a los tres archivos: retirar etiquetas IVTFF, spans entre llaves y spans entre corchetes, pasar a minúsculas y extraer secuencias ASCII `[a-z]+`. La clase se leyó solo de `$L=A/B`; se rechazaron asignaciones repetidas contradictorias.

Para cada folio con al menos una línea que contiene el token exacto `daiin`, se calculó:

`residuo_f = (líneas con daiin que empiezan por daiin / líneas con daiin) - media_f(conteo de daiin / número de tokens de cada línea con daiin)`

El segundo término es la expectativa bajo un control sencillo que permuta uniformemente los tokens dentro de cada línea, conservando el multiconjunto y la longitud de cada línea. Después se promediaron los residuos dando el mismo peso a cada folio. Los intervalos percentiles del 95 % remuestrean folios dentro de cada transcripción (50.000 réplicas). Para la comparación entre transcripciones se usó además una muestra emparejada de folios B presentes y con `daiin` en las tres vistas: los mismos 76 folios físicos, remuestreados conjuntamente.

No se combinan las transcripciones como si fueran observaciones independientes. Los hashes de las fuentes y los datos completos están en el JSON adjunto; el script usa solo la biblioteca estándar y puede ejecutarse desde la raíz del repo con `python scripts/audit_daiin_transcription_sensitivity.py`.

## Resultados: todos los folios B con líneas de daiin

| Transcripción | Folios B | Líneas con daiin | Ocurrencias | Inicios observados | Inicios esperados bajo el control | Residuo medio por folio (IC bootstrap 95 %) |
|---|---:|---:|---:|---:|---:|---:|
| ZL3b | 77 | 283 | 314 | 91 | 33,264 | 0,2176 [0,1433; 0,2949] |
| ZL3a | 77 | 283 | 314 | 91 | 33,258 | 0,2176 [0,1432; 0,2953] |
| IT2a | 76 | 285 | 316 | 88 | 34,435 | 0,1990 [0,1261; 0,2751] |

Los folios A sirven aquí como comparación descriptiva: el residuo medio por folio es −0,0084 en ZL3b, −0,0085 en ZL3a y −0,0183 en IT2a; sus intervalos bootstrap incluyen cero. Para B, 48/77 folios son positivos en ZL3b y ZL3a, y 46/76 en IT2a.

## Muestra emparejada de 76 folios B

| Transcripción | Líneas con daiin | Ocurrencias | Inicios observados | Inicios esperados | Residuo medio por folio (IC bootstrap 95 %) |
|---|---:|---:|---:|---:|---:|
| ZL3b | 280 | 311 | 91 | 32,964 | 0,2217 [0,1464; 0,3001] |
| ZL3a | 280 | 311 | 91 | 32,957 | 0,2217 [0,1464; 0,3001] |
| IT2a | 285 | 316 | 88 | 34,435 | 0,1990 [0,1267; 0,2751] |

En el bootstrap emparejado, la diferencia ZL3a−ZL3b tiene IC 95 % [0,00000; 0,00003]. La diferencia IT2a−ZL3b es −0,023, con IC 95 % [−0,0467; −0,0003]. Esta última diferencia es pequeña frente al residuo positivo de B y se interpreta como variación entre lecturas, no como evidencia de una función distinta.

## Interpretación

El exceso de inicios de `daiin` en B sobrevive a la ponderación por folio y aparece en las tres transcripciones, también al restringir el análisis a los mismos 76 folios B. La similitud casi exacta entre ZL3a y ZL3b y la estimación algo menor en IT2a indican que las decisiones de transcripción afectan a la magnitud, pero no cambian el signo en esta comparación.

El resultado aporta una comprobación de robustez del patrón posicional ya observado. No permite decidir si `daiin` es palabra, marcador, elemento de una transformación criptográfica o producto de otro mecanismo. El control solo descarta la intercambiabilidad uniforme de posiciones dentro de línea bajo esta tokenización.

## Limitaciones y siguiente paso

- `daiin` se eligió tras análisis anteriores; la selección histórica no queda corregida por estos intervalos.
- Los folios pertenecen a un solo manuscrito; el bootstrap foliar no convierte las páginas en manuscritos independientes.
- El control ignora sintaxis y dependencias entre posiciones; no compara con un modelo lingüístico ni con una hipótesis de cifrado.
- La tokenización ASCII excluye lecturas inciertas y códigos extendidos según la política existente; la conformidad IVTFF completa sigue pendiente.
- La biblioteca local de conocimiento `~/voynich-kb` no está disponible en este entorno. La búsqueda del repo no encontró una sensibilidad equivalente con residuo foliar emparejado en tres transcripciones.
- Siguiente paso útil: evaluar este patrón en un diseño prospectivo por hojas físicas, con selección de token y reglas fijadas antes de mirar los folios retenidos. No tratar las transcripciones como replicaciones independientes.

## Autoauditoría

**Conocimiento del objetivo**: el token exacto `daiin` y su posición fueron elegidos por resultados previos. Las cifras son condicionales a esa selección; el diagnóstico no es confirmatorio.

**Implementación que puede degradar la señal**: la eliminación de etiquetas, llaves y corchetes y el filtro ASCII pueden alterar límites o excluir lecturas. Se conserva la misma política entre las tres vistas, pero no se demuestra que represente íntegramente IVTFF.

**Extrapolación**: las afirmaciones se limitan a `daiin`, a estas tres transcripciones y al control de permutación descrito. No se descarta ninguna clase de explicación.

**Alcance de resultados negativos**: no se evalúa ni se refuta una teoría completa. El residuo cercano a cero en A es una comparación descriptiva.

**Comportamiento del control**: bajo intercambiabilidad dentro de línea, la expectativa es `conteo(daiin)/número de tokens` por línea. En B produjo 33–34 inicios esperados, frente a 88–91 observados; en A, 70–75 esperados frente a 59–60 observados. La diferencia muestra que el control no describe el patrón de B; no establece por qué existe ni lo traduce.

**Revisión**: se informa como sensibilidad exploratoria, se limita toda interpretación a la robustez posicional y se evita atribuir significado semántico.
