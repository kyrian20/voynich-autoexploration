# Sensibilidad por folio de la familia EXP-593 — 30-12-2026

## Acción

Se reconstruyó desde data/transcriptions/eva_zl3b.txt el contraste por página/folio para los tres tokens exactos ya incluidos en EXP-593: daiin, dain y daiiin. La fuente coincide con SHA-256 bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc.

La reconstrucción reproduce los denominadores archivados: 5.376 registros con tokens, 39.594 tokens, 853 ocurrencias de daiin y 740 líneas que lo contienen. Para daiin reproduce también 423 líneas A, 283 B y 34 sin clase; inicios A/B/desconocido 60/91/10.

## Corrección por la familia de tres variantes

Se ejecutó un bootstrap estratificado por páginas dentro de A y B, con 20.000 réplicas y semilla 20261230. Se construyó un intervalo simultáneo max-|z| para las tres variantes existentes, en lugar de tratar daiin como si hubiera sido elegido antes de explorar el vocabulario.

| Token | Diferencia media de tasa por página A − B | IC simultáneo 95 % |
|---|---:|---:|
| daiin | −0,179871 | [−0,291032; −0,068709] |
| dain | −0,139055 | [−0,315743; +0,037634] |
| daiiin | −0,250000 | [−0,625000; +0,125000] |

La diferencia para daiin permanece separada de cero bajo esta corrección limitada a tres variantes. Las otras dos variantes no. Esto es una comprobación de sensibilidad de una familia pequeña ya explorada, no una corrección por búsqueda entre todo el vocabulario.

## Limitaciones

- Análisis retrospectivo; no es confirmatorio ni estaba prerregistrado.
- La corrección solo cubre las tres variantes ya nombradas en EXP-593.
- Las unidades son páginas/folios de transcripción, no particiones disjuntas por hoja física.
- ZL3b es una transcripción de un único manuscrito.
- No se ha recuperado plaintext ni evaluado traducción.
- No se asigna un nuevo ID EXP ni se modifica ningún resultado congelado.

## Reproducibilidad

Script: scripts/audit_daiin_folio_cluster_sensitivity.py
Pruebas: tests/test_daiin_folio_cluster_sensitivity.py
El workflow voynich-check.yml ejecuta la prueba, genera JSON/Markdown y conserva SHA-256 como artefacto.
