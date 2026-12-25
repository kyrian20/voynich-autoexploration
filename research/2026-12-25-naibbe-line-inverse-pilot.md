# Naibbe v2: piloto inverso por líneas — 2026-12-25

## Estado de ejecución

- Repositorio: `kyrian20/voynich-autoexploration`
- Rama: `research/naibbe-line-inverse-20261225`
- Commit ejecutado: `94c9d4671f7c601199311025c6a64668d08ee715`
- GitHub Actions run: [51747845824](https://github.com/kyrian20/voynich-autoexploration/actions/runs/51747845824) — **success**.
- Job `inverse`: todas las etapas completadas; las pruebas de round-trip y el inversor de líneas terminaron correctamente.
- Artefacto: `naibbe-line-inverse-pilot`, SHA-256 `798bcdae5670abc763b09b99c01ab8e1d7e7088266a7dd4c9a9cafccb70d95f3`.

## Diseño

- Cifrador fijado: Naibbe v2, upstream `5145f526b52741a6dca14201147f687e62c7162e`.
- Entrenamiento: 500 líneas filtradas de César, *De Bello Gallico* (SHA-256 `026e9c30e84e2418936db5784c1857c30780066df0ae724c959846aac75b1e33`).
- Prueba exploratoria: primeras 40 líneas P0 de ZL3b EVA que contienen al menos tres tokens; 362 tokens EVA y 1.546 caracteres tras eliminar los espacios de cada línea (SHA-256 del archivo `bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc`).
- Se conservaron todas las alternativas inversas; se compararon muestreo uniforme, prior de mazo y prior de mazo más trigramas latinos.
- Semillas: 19, 2706 y 20261225.

## Resultados

- 24.239 tipos de tokens de glifo en el inventario inverso; 99 tipos ambiguos y 24.140 unívocos.
- Solo **22/40 líneas** admitieron una ruta inversa completa; **18/40 (45%)** no tuvieron ninguna.
- Los candidatos producidos en las líneas recuperables son cadenas de letras, pero no existe texto original conocido con el que medir recuperación. No se han recuperado palabras ni frases verificables.
- Las pruebas del cifrador original sí pasaron: composición de mazo de 78 cartas, round-trip de avance y separación aleatoria real de letras con reciclaje de mazo. En ambos controles: cero reintentos por ambigüedad.

## Interpretación y límites

Este resultado **no es un desciframiento** ni evidencia de que Naibbe sea el sistema del manuscrito. La falta de ruta en 18 líneas indica incompatibilidad entre parte de la secuencia observada y el inventario de salida invertible bajo esta configuración; no debe ocultarse ni repararse a posteriori. Las 22 salidas restantes son alternativas condicionadas por el modelo, no traducciones. Los espacios EVA se eliminaron y no se interpretaron como límites de palabras. El modelo lingüístico se entrenó en César y se reinició en cada línea; no se usaron imágenes, folios como pistas ni cribas semánticas.

## Decisión siguiente

1. Congelar este piloto y sus hashes; no ajustar los parámetros sobre estas 40 líneas.
2. Antes de aplicar otra vez al manuscrito, validar el pipeline con textos latinos de un **autor distinto** al de entrenamiento, cifrados con el Naibbe fijado y con separación de letras/espacios aleatorizada.
3. En ese control conocido, medir por separado recuperación exacta de letras, límites de glifos y palabras; introducir de forma explícita inserción y eliminación de espacios y publicar cobertura de rutas completas.
4. Si el control externo no recupera el texto conocido bajo condiciones ciegas, detener esta configuración del inversor y registrar el fallo, en lugar de interpretar las salidas Voynich.

## Recibos del artefacto

- Script piloto: `caeec7e9a678d8f115f41fd37166bd02aea766442797c4bdde75455a631b9298`
- Módulo Naibbe fijado: `8a28fc7677a9a117ad79e8060b42059eb17069bea58d82ccf7ef1f0747ea06b7`
- Tablas Naibbe: `4e7cfd54b7ec66515d39a51e11ec97e8e19b643b0b189124eebc3982e707dcec`
- JSON de resultados: `ea47f74ef8b1377f60c0d5eb6f77648ed9efde480b793458dd9e1342de7ca195`
- Prueba del inversor: `3e5f05f5fd7b7b7759bc79b138c11ce2e8d4c49d7067e78fb1be305a38a06480`

