# Research approach: plectative information fusion
**Destiny Rai-Ko Pulvermacher** · ORCID 0009-0003-9431-1001 · 17 December 2026 · [PORL v1.0](../LICENSE)

## Motivation
The overarching conceptual framework is the working paper [Tensor der Realitäten (TdR)](https://doi.org/10.5281/zenodo.18727529) (Tensor of Realities; DOI: 10.5281/zenodo.18727529). The present project is a methodological development within that research programme. [Tensor-Sim v1.17.1](https://doi.org/10.5281/zenodo.18301082) is a separate related research tool; no code was reused from it.

Every local observer has a limited view of an object. Complementary observations can recover otherwise missing information; shared observations allow comparisons and disagreement detection. This project explores local measurements, source identities, event markers and adjacency relations as inputs to a spatial representation, rather than assuming a global metric coordinate system in the fusion stage.

The author's preceding research, *Lokale Struktur von Raum, Gravitation, Zeit und Materie* (extended compilation, 16 December 2026), distinguishes emission, propagation and absorption and describes a local double-marker method. The latter is adapted here. The separate hypothesis concerning gravitationally dependent emission impulse structure is not treated as verified by this prototype.

The local physical manuscript is referenced by its [Lokale Struktur von Raum, Gravitation, Zeit und Materie](https://github.com/RaikoPulvermacher/Lokale-Struktur-Raum-Gravitation-Zeit-Materie) GitHub repository only; no separate DOI has been assigned.

## Research question
Can a computational agent learn a spatial representation from local event-indexed observations and their verifiable relations without receiving a pre-defined global metric geometry?

## Prototype
Three observers are associated with red, green and blue. Each records synthetic feature identifiers, measurement values, locally observed adjacency and uncorrected local timestamps. A marker and acknowledgement protocol associates records with identified scene events. A separate fusion station validates the records, decodes the cyclical channel terms, preserves source provenance and combines records by marker and feature identifier. The seven nonempty RGB combinations encode coverage by one, two or three observers; the empty state denotes no observation. Majority agreement is recorded separately from coverage.

The current additive structure deliberately preserves multiple source terms, unlike some proposed non-associative pleccative arithmetic variants. The cyclical multiplication implements the rule illustrated in the original screenshot. The extension and reversible channel encoding are explicit implementation choices, not established physical laws.

## Limitations
A conventional geometric simulator generates synthetic inputs; true coordinates are used for rendering only and are unavailable to the fusion function. Known synthetic feature identifiers replace the unsolved task of matching features across real images. The reconstruction is topological/relational, not an independently derived metric 3D model. No trained AI has yet been evaluated. The marker association does not establish absolute simultaneity. The RGB channels represent observer provenance, not optical spectra. The present simulation does not test gravitational emission, redshift, blueshift or cosmological expansion.

## Next experiments
Compare the prototype against ordinary provenance and sensor-fusion baselines, including ablation of cyclical multiplication. Test imperfect feature correspondence, motion, unknown clock offsets, correlated errors, and different geometries. Train an agent using only local observations and evaluate whether topology, dimension and metric properties can be learned and generalized to unseen environments.
