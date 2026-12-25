# Corrección metodológica del inversor Naibbe v2 — 2026-12-25

## Hallazgo

Al revisar el inversor del piloto, se detectó una discrepancia entre el cifrador fijado y el inventario inverso construido por `research/naibbe-line-inverse-pilot.py`.

El módulo Naibbe v2 está configurado con `UNAMBIGUOUS = True`. Durante el cifrado, rechaza un bigrama si su concatenación de glifos corresponde a más de un par posible (prefijo, sufijo), y también rechaza colisiones con glifos unigramas. Sin embargo, el constructor inverso del piloto recorría todos los pares de `bigram_catalog` sin filtrar los tokens con más de un par. Por tanto, admitía como posibles salidas del cifrador algunos tokens que el propio cifrador no emitiría en su modo normal.

El informe piloto contabilizaba 24.239 tipos de tokens inversos, de los que 99 tenían más de una alternativa de texto. Esta ambigüedad no debía tratarse como una característica normal del canal: esos bigramas colisionados son rechazados explícitamente por el cifrador. En consecuencia, el resultado anterior de 22/40 líneas con ruta completa puede estar inflado y no debe usarse como estimación válida de cobertura.

## Corrección aplicada

Se actualizó `research/naibbe-dead-end-audit.py` para reconstruir el inventario emisor-compatible desde las tablas Naibbe fijadas:
- conserva los unigramas;
- excluye bigramas cuyo token tenga más de un par posible;
- excluye bigramas que colisionen con un token unigrama;
- mantiene el cálculo de probabilidades por pares de cartas;
- reutiliza el parser EVA del piloto congelado;
- no corrige ni normaliza caracteres EVA.

La corrección está en el commit `fd6b7a66980f3269d2c8dda5f56e576f1110e963`, rama `research/naibbe-dead-end-audit-20261225`.

## Estado de validación

El commit correctivo está publicado, pero todavía no hay una ejecución de GitHub Actions asociada que valide esta versión. Los commits realizados mediante el conector no han disparado automáticamente el workflow. Por tanto, no se publica aquí ningún nuevo porcentaje de cobertura ni se afirma que la corrección haya superado el pipeline.

Workflow previo (solo validó la versión diagnóstica anterior, que reutilizaba el inventario defectuoso): https://github.com/kyrian20/voynich-autoexploration/actions/runs/51790116565

## Consecuencia para la interpretación

Hasta que la versión corregida se ejecute y se compare dos veces:
1. retirar la cifra 22/40 como resultado de cobertura fiable;
2. conservarla únicamente como resultado histórico del inversor permisivo;
3. no interpretar ninguna salida de texto del piloto como lectura del manuscrito;
4. validar después el inversor corregido con texto latino de autor distinto al entrenamiento, con estado del mazo oculto y espaciado aleatorizado.

Este hallazgo no demuestra ni refuta que Naibbe esté relacionado con el Voynich. Corrige una incoherencia interna del modelo inverso que debía resolverse antes de seguir interpretando resultados.
