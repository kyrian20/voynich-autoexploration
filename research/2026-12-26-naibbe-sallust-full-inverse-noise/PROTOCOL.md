# Full Naibbe blind-inverse pilot: Caesar to Sallust with independent space noise

Protocol frozen before execution — 2026-12-26. Synthetic known-plaintext control only; no Voynich folio test and no decipherment.

## Frozen design
- Forward model: Greshko Naibbe v2, 78-card deck, upstream commit 5145f526b52741a6dca14201147f687e62c7162e; contextual reference aaf31b50f549b7f987a9c20e24f420c4656b7432.
- Training: Julius Caesar, De bello Gallico, first 500 eligible lines in the repository snapshot.
- Test: Sallust, Bellum Catilinae, first ten eligible sections in the extracted source snapshot.
- Seeds: 19, 2706, 20261226. The same ten passages are reused across seeds; repetitions are not independent texts.
- Noise grid: (delete, insert) = (0,0), (0.10,0), (0,0.10), (0.25,0), (0,0.25), (0.25,0.25).
- Decoders: (1) uniform sampling over complete inverse readings conditional on observed space-channel likelihood; (2) Viterbi with marginal card probabilities; (3) Viterbi with marginal card probabilities plus a Caesar-trained character trigram prior.
- The channel rates are supplied to the decoder. No test-author adaptation is permitted.
- Endpoints: character edit error and exact-line recovery; glyph-token boundary F1; Caesar-trained word-segmentation boundary F1, word-span F1 and word error rate.
- No Cicero training or tuning; no Voynich folios or image-derived cribs.

## Sources and licences
- Naibbe implementation and table: Greshko, The Naibbe cipher, Cryptologia (2025), DOI 10.1080/01611194.2025.2566408. Upstream code/data licence is MIT with citation condition; preserve copyright notice and cite the paper. Exact upstream revision: 5145f526b52741a6dca14201147f687e62c7162e.
- Caesar corpus: Project Gutenberg eBook #218, Cæsar's Commentaries, Books I–IV, Latin text.
- Sallust corpus: Perseus Digital Library, Catilina, ed. Axel W. Ahlberg (1919), canonical-latinLit commit ec4cd4eacc2fb15239e769bb45e8cc4770ee2412, source blob 24f549cff472edfc16ec452aa49766de53429f3c; CC BY-SA 4.0. The stored ten-section excerpt includes attribution and normalization details.

## Scope and limitations
The forward encryption uses the pinned 78-card implementation. The inverse uses marginal no-replacement card-pair probabilities, not a joint posterior over evolving deck order/state. It retains upstream-admissible token readings but excludes bigram decompositions rejected by the upstream UNAMBIGUOUS mode. Naibbe removes plaintext spaces, so word recovery is a separate endpoint. This pilot does not test the 52-card variant and cannot establish that the Voynich was produced by Naibbe.

## Execution contract
GitHub Actions runs the script twice, requires byte-identical JSON, records SHA-256 hashes for code/tables/corpora/results, and uploads an artifact. No EXP number is assigned until historical registry conflicts are reconciled.
