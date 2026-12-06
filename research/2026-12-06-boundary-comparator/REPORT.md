# Fronteras distintas de y→q: Voynich frente a autocita y Naibbe · 2026-12-06

**Diagnóstico exploratorio reproducido.** Continúa la [prueba de copia literal](../2026-12-06-boundary-copy-holdout/REPORT.md). No es una comparación confirmatoria, prueba de lenguaje ni descifrado.

## Prueba y resultado

Sobre los primeros bloques P0 hasta llenar unas 10 830 posiciones de palabra por edición, insertamos las salidas comparadoras preservando la geometría Voynich de páginas, líneas y cortes. Medimos información mutua entre el último glifo EVA de la primera palabra y el inicial de la siguiente, restando la media de 99 permutaciones de inicial dentro de página, posición (primera, media, última frontera) y ambas longitudes. Tratamos ch, sh, cth, ckh, cph y cfh como unidades; la coma y otras lecturas inciertas son barreras. Excluimos pares repetidos exactos y toda segunda palabra con q inicial, no solo el par y→q.

| Plantilla | Voynich, bits | Autocita Timm–Schinner | Variante Naibbe, 3 semillas |
|---|---:|---:|---:|
| ZL3b | 0,05943 | 0,01516 | 0,00104–0,00348 |
| IT2a | 0,07125 | 0,01210 | −0,00005–0,00388 |

Con repeticiones exactas permitidas, Voynich conservó 0,05851–0,07084 bits, autocita 0,01291–0,01559 y Naibbe −0,00002–0,00418. La autocita con su propia disposición de líneas (páginas artificiales de 29 líneas) da 0,00911 bits bajo el filtro estricto. La modificación para permitir repeticiones no invirtió el orden. Bajo esta implementación, ninguna de las dos salidas comparadoras reproduce el tamaño de la señal en ambas plantillas.

**Control de recuperación:** la variante de 52 cartas se alimentó con el principio del Dante segmentado archivado por Greshko y no elimina espacios. El decodificador publicado, en modo básico y sin compuestos, y nuestra enumeración independiente con rechazo de bigramas que colisionen con unigramas coincidieron en los recuentos: en cada realización hay 27 645 bloques, sin bloques con el original ausente; 99,23–99,31 % son inequívocos y quedan 192–212 ambiguos. No equivale a recuperar el espaciado natural, la puntuación ni cualquier texto, y tampoco prueba que exista un texto oculto en el Voynich. La salida también conserva una enumeración relajada que deliberadamente admite bigramas imposibles en esta codificación y, por ello, sobrestima la ambigüedad.

## Reproducción

Entorno probado: Node.js 24.22.3; para el chequeo del decodificador publicado, Python 3.12.16 con pandas 2.2.3. Usar los archivos originales, en este orden (hash Git del blob, no SHA-256):

1. [ZL3b](https://github.com/kyrian20/voynich-autoexploration/blob/b7bdeb61de10772fbfd497e9ab7192cb2870e5bd/data/transcriptions/eva_zl3b.txt), `2a4533ab9bdfa85db9bad602d590978953055df1`.
2. [IT2a](https://github.com/kyrian20/voynich-autoexploration/blob/b7bdeb61de10772fbfd497e9ab7192cb2870e5bd/data/transcriptions/eva_it2a.txt), `4d6d3f2537b1f507a257529b49c94af7d6e03446`.
3. [Timm–Schinner, salida archivada](https://github.com/TorstenTimm/SelfCitationTextgenerator/blob/a6ede2202dd7ad6285ce2c007bf22c2a0e7709b7/graphs/GeneratedText/generated_text.txt), `31b5f847097d6c31e210d1ebc23ea9878f456607`.
4. [Greshko, tablas](https://github.com/greshko/naibbe-cipher/blob/5145f526b52741a6dca14201147f687e62c7162e/references/naibbe_tables.csv), `5cd34fb81d80faf3b4d57dbf1719c05ffde25302`.
5. [Greshko, Dante segmentado](https://github.com/greshko/naibbe-cipher/blob/5145f526b52741a6dca14201147f687e62c7162e/respaced_plaintext/divcom_pre_encryption_respaced_plaintext.txt), `cc69f3081c32d5ec9ba3a82d178219f4d39d56ac`.

```sh
node run.js ZL3b.txt IT2a.txt timm.txt tables.csv dante.txt > strict.json
node run.js ZL3b.txt IT2a.txt timm.txt tables.csv dante.txt --keep-repeats > repeats.json
python check-published-decoder.py greshko/decrypt_naibbe.py run.js tables.csv dante.txt > published-decoder.json
```

Para el último comando, obtener [decrypt_naibbe.py](https://github.com/greshko/naibbe-cipher/blob/5145f526b52741a6dca14201147f687e62c7162e/decrypt_naibbe.py) del commit indicado. Semillas de cifrado: 19, 20261206 y 2706; permutaciones: 20261206. No se incluyen los corpus ni el código del decodificador original. Cita: Michael A. Greshko (2025), [The Naibbe cipher](https://doi.org/10.1080/01611194.2025.2566408), Cryptologia; [licencia del código original](https://github.com/greshko/naibbe-cipher/blob/5145f526b52741a6dca14201147f687e62c7162e/LICENSE).

## Auditoría y límite

Las plantillas usan la geometría Voynich por diseño, no para ajustar el tamaño de la señal; no igualan vocabulario, longitudes marginales ni cantidad final de fronteras. Excluir q afecta a los tres mecanismos de forma no necesariamente equivalente; es una prueba específica de lo que queda sin ese prefijo. Repartir en nuevas líneas puede introducir o romper vecindades nativas. La observación de autocita en líneas nativas reduce, pero no elimina, esa salvedad. No hay folios físicamente reservados para esta comparación, y las dos transcripciones y tres semillas no aportan testigos independientes. La autoría de las fuentes externas no implica revisión de este resultado.

Siguiente contraste: [variante contextual de Naibbe de PROJECT ZERO1, caps. 33–34](https://project-zero1.com/voynich/en.html), que intenta recuperar parte de y→q sin cambiar el mensaje; comprobar cuánto del patrón restante reproduce en cuadernos reservados, además de recuperar el texto de control con el decodificador publicado. No confundir la comparación de información mutua de este piloto con la pérdida predictiva de la prueba anterior.
