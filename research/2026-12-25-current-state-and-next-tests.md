# Estado de investigación y siguiente decisión — 2026-12-25

## Resumen ejecutivo

**No existe todavía desciframiento ni traducción verificable del Manuscrito Voynich.** El trabajo ha producido diagnósticos estructurales, auditorías de transcripción/corpus y ensayos controlados de cifrado; ninguno ha recuperado texto plano con significado validado.

La prioridad inmediata no es generar más candidatos de lectura sobre el Voynich, sino validar el instrumento de inversión de Naibbe con texto conocido, autor independiente y separación de espacios perturbada, antes de volver a aplicarlo al manuscrito.

## Evidencia operativa reciente en el repositorio

### 1. Control independiente Vergil → Tacitus (24-12-2026)

Informe: `research/2026-12-24-naibbe-tacitus-independent-space-noise.md` (en el historial del repositorio).

- Control simplificado derivado de Naibbe con digrafos fijos; **no** es implementación completa de la máquina Naibbe ni una prueba sobre el Voynich.
- Entrenamiento con Virgilio, *Eneida*; prueba reservada con Tácito, *Agricola*.
- 30 secciones de Tácito reutilizadas en tres semillas (90 ejecuciones; no son 90 textos independientes).
- Con ruido cero, el mejor prior lingüístico obtuvo error de letras de 0,011%, pero error de palabras de 70,09%; incluso el oráculo con letras perfectas tuvo error de palabras de 70,02% y 0/90 pasajes con recuperación exacta de palabras.
- Diagnóstico central: el canal simplificado permite recuperar letras, pero no resuelve los límites de palabra. El experimento tampoco modela el estado completo del mazo ni el espaciado variable de Naibbe.

### 2. Piloto inverso Naibbe v2 por líneas (25-12-2026)

Informe: `research/2026-12-25-naibbe-line-inverse-pilot.md`.

- GitHub Actions run 51747845824: **success**; commit ejecutado `94c9d4671f7c601199311025c6a64668d08ee715`.
- Cifrador fijado a Naibbe v2; entrenamiento con 500 líneas de César, *De Bello Gallico*.
- Prueba exploratoria con 40 líneas P0 de ZL3b EVA (362 tokens y 1.546 caracteres tras quitar espacios por línea).
- El inventario inverso contiene 24.239 tipos de tokens; 99 ambiguos.
- Solo 22/40 líneas admitieron una ruta inversa completa; 18/40 no tuvieron ruta.
- Las 22 salidas son alternativas condicionadas por el modelo: no se conoce el texto plano original y no se puede medir recuperación de palabras o letras frente a una verdad de referencia.
- **Conclusión:** no es desciframiento ni evidencia de que Naibbe sea el sistema del Voynich. No se deben escoger ni reparar salidas a posteriori.

## Contexto científico externo que modifica las prioridades

1. **Unidades de análisis:** Rozanova y Temerev (arXiv:2608.17096, 17-08-2026) cuestionan empíricamente que glifos = letras, cadenas entre espacios = palabras y espacios = separadores inequívocos. Su resumen informa de dependencia en los bordes de los tokens, débil predictividad entre tokens y dos regímenes de separadores. Es un preprint, no un consenso definitivo, pero hace imprescindible repetir los análisis bajo unidades alternativas.
2. **Restricciones posicionales:** Kinnison, *The Voynich Manuscript’s positional entropy collapse* (Cryptologia, publicado online 07-09-2026; DOI 10.1080/01611194.2026.2697318), comunica un perfil posicional de baja entropía que también puede reproducirse con un cifrado verbose de sustitución. Por tanto, un buen ajuste estadístico no identifica por sí solo el mecanismo real.
3. **Hipótesis de generación dinámica:** Timm (Cryptologia, 07-09-2026; DOI 10.1080/01611194.2026.2693462) defiende que la distribución del vocabulario cambia a lo largo del manuscrito y propone generación por autocopia/modificación. Debe tratarse como hipótesis contrastable, no como explicación establecida.
4. **Orden físico de los bifolios:** Layfield y Davis, “Singulion Structure and the Voynich Manuscript”, *Digital Medievalist* 19 (2026), publicado 10-07-2026, proponen que los bifolios se escribieron/decoraron individualmente y luego se encuadernaron en una secuencia incorrecta. Su análisis LSA y la evidencia codicológica respaldan una hipótesis de reordenación, pero no proporcionan una traducción. Antes de usar secuencias de páginas como contexto, hay que respetar las relaciones conjoint/confoliate y distinguir el orden actual del hipotético.
5. **Validación de anuncios de desciframiento:** la cobertura de *Le Monde* (16-11-2026) documenta anuncios recientes de “desciframiento” generados con IA sin claves reproducibles o validación suficiente. Refuerza la regla de no presentar paráfrasis plausibles como traducción.

## Situación por áreas

| Área | Estado | Lectura correcta |
|---|---|---|
| Transcripción y parser IVTFF | Auditorías y correcciones específicas; parser v7 con cero desacuerdos entre parsers en ZL3b/ZL3a bajo la política documentada | Acuerdo de parser no equivale a certificación total del formato ni de todas las lecturas |
| Identidad de corpus y reproducibilidad | Se han identificado errores históricos y resultados que siguen bloqueados hasta reproducirse | No reutilizar automáticamente resultados antiguos |
| Regularidades posicionales y morfológicas | Hay patrones reproducibles y sensibilidad a segmentación/normalización | Estructura no equivale a significado |
| Anclas semánticas (p. ej., daiin→dam) | No admitidas como texto plano conocido | La coincidencia puede explicarse por restricciones de posición y bordes |
| Cifrados Naibbe | Un control simplificado recupera letras pero falla en palabras; el piloto de Naibbe v2 no logra ruta inversa para 45% de las líneas | Herramienta aún no validada para atacar el manuscrito |
| Traducción | **No validada** | No hay frase o palabra del manuscrito traducida con prueba independiente |

## Próximo protocolo recomendado (congelar antes de ejecutar)

1. Mantener congelados los dos resultados negativos/diagnósticos anteriores; no reajustar sus parámetros sobre las mismas líneas Voynich.
2. Crear un control ciego de Naibbe v2 completo con texto latino de un autor distinto de César (por ejemplo, Tácito), con texto plano y segmentación originales sellados hasta el final.
3. Aplicar el cifrado completo fijado, con estado real del mazo y reglas reales de respaciado; añadir inserción y eliminación de espacios en niveles preregistrados.
4. El decodificador no debe conocer el texto, las tasas de ruido, los límites de palabra ni las líneas originales. Registrar por separado: cobertura de rutas completas, error de caracteres, F1 de límites de glifo, F1 de límites de palabra, error de palabras y recuperación exacta de pasajes.
5. Comparar contra controles nulos y un oráculo de letras para aislar el cuello de botella de segmentación. Separar las semillas de los textos: el número de semillas no debe inflar el tamaño muestral.
6. Repetir con una segunda lengua o un segundo autor solo después de publicar el primer protocolo y sus criterios de aprobación.
7. **Regla de parada:** si el control no recupera texto conocido de forma ciega y reproducible, abandonar esta configuración del inversor; no aplicarla al Voynich ni reinterpretar sus salidas.
8. En paralelo, preparar una auditoría de robustez de las hipótesis de unidades (glifo/token/separador) y del orden de bifolios, sin asignar significados.

## Fuentes externas

- Rozanova & Temerev (2026), arXiv: https://arxiv.org/abs/2608.17096
- Kinnison (2026), DOI: https://doi.org/10.1080/01611194.2026.2697318
- Timm (2026), DOI: https://doi.org/10.1080/01611194.2026.2693462
- Layfield & Davis (2026), *Digital Medievalist*: https://journals.openedition.org/digitalmedievalist/2331
- Bowern & Lindemann (2021), revisión lingüística: https://doi.org/10.1146/annurev-linguistics-011619-030613

## Dictamen a 25-12-2026

La investigación está **activa y metodológicamente más controlada**, pero sigue en fase de caracterización y validación de métodos. La hipótesis de cifrado sigue abierta; el canal Naibbe no ha pasado todavía un control ciego completo; no hay traducción. El siguiente avance de calidad será superar o refutar el control externo, no producir una lectura que “suene” convincente.
