# RNA scaffold design: the same problem, 2011 and 2026

In 2011 we published an RNA scaffold that organized two enzymes inside living
*E. coli* and raised hydrogen output about fourfold ([Science 333:470-474](https://doi.org/10.1126/science.1206938)).

This repository takes that same design problem, states it the way a 2026
inverse folding tool expects, and records what the tool does with it.

The tool does not fail. It succeeds in under a twentieth of a second. The
subject of this repository is what the task definition left out.

Camille Delebecque, first author of the original work.

## Reproduce the folding results

```
pip install ViennaRNA
python scripts/verify.py
```

Under one second. It recomputes every folding number quoted below from the
sequence and the frozen targets in `data/`, compares each against the published
value, and exits non-zero on any disagreement. Expected output is in
`results/verify_output.txt`.

## What was found

### 1. Optimizing the fold rewrites the protein binding sites

D0 is a 105-nucleotide RNA carrying an MS2 aptamer at positions 11 to 24 and a
PP7 aptamer at positions 45 to 69, 39 nucleotides in total. Those aptamers are
not structure. They are interfaces that two coat proteins read.

Asked only to produce a sequence whose minimum free energy structure equals the
reconstructed target, the solver succeeded on every seed and changed 26 to 30
of those 39 nucleotides. The MS2 loop became AAA in place of UCA. The PP7 loop
became GAAAAA in place of AUAUGG.

Adding the 60 nucleotides of both complete hairpins as hard constraints, which
leaves 45 positions free, the solver succeeded again, just as fast.

| Run | Fixed nt | Exact target matches | Recognition motif changes |
| --- | ---: | ---: | --- |
| AutoKit, 10-pair target, shape only | 3 | 3 of 3 seeds | 26 to 30 of 39 nt |
| AutoKit, 10-pair target, full hairpins fixed | 60 | 3 of 3 seeds | none |
| RNAinverse, 10-pair target, full hairpins fixed | 60 | 2 of 3 seeds | none |
| AutoKit, 11-pair target, full hairpins fixed | 60 | 3 of 3 seeds | none |

The search was never the limiting step. The specification was.

### 2. The 2011 sequence already sat at the target

Under ViennaRNA 2.8.0 at 37 °C, the minimum free energy structure of the
original sequence reproduces the intended terminal clamp (pairs 1-105, 2-104,
3-103, 4-102), both binding hairpins (5-30 and 42-72), and the U31-A100 pair
that distinguishes the eleven-pair reading of the design.

### 3. How the target was drawn changes the answer by sevenfold

The published drawing supports ten central spacer pairs. The Nature Protocols
caption specifies eleven. The two reconstructions differ by a single base pair.

| Target reconstruction | Exact-target probability | Mean nucleotide-state error |
| --- | ---: | ---: |
| Ten central spacer pairs | 6.90% | 3.55% |
| Eleven central spacer pairs | 48.33% | 2.53% |

Same sequence, same ensemble, same software. The sevenfold difference in
exact-target probability comes entirely from how the target was written down,
and the two readings disagree about individual nucleotides by only one
percentage point. A single exact-structure probability is a poor summary of
folding quality.

## What this does not show

- Nothing was tested in a cell. No new molecule was made or measured.
- No claim is made that the redesigned sequences fail to bind their proteins.
  Their recognition sequences changed. Binding was not assayed.
- No better scaffold is claimed, and no improvement in hydrogen output.
- Three seeds on one easy instance cannot rank methods. This is not a
  benchmark of AutoKit against RNAinverse.
- The targets are reconstructions from published drawings, frozen before any
  optimization was run. They are not recovered digital originals and not
  experimentally solved structures.
- The fourfold hydrogen increase belongs to D0. The larger 48-fold result in
  the original paper belongs to the two-dimensional scaffold D2.

## How this was produced

The computational replay was carried out with AI assistance. I specified the
questions, froze both target reconstructions before any optimization was run,
ran released code without modifying it, and verified the outputs independently
under a different ViennaRNA version. The verification script in this repository
reproduces the folding numbers from scratch.

One RNAinverse run reported an internal distance of zero but failed independent
validation at base-pair distance 7. It is retained as a failure rather than
discarded. See [METHODS.md](METHODS.md).

## Layout

```
data/
  d0_sequences.fasta        historical sequences, from the Science supplement
  targets/                  the two frozen target reconstructions
  recognition_motifs.json   aptamer coordinates and reference complexes
scripts/
  verify.py                 recomputes and checks every folding number
results/
  autokit_summary.csv       solver outcomes, transcribed from the replay report
  verify_output.txt         expected output of verify.py
METHODS.md                  software versions, commits, parameters, the failure
PROVENANCE.md               where every sequence and coordinate came from
```

## Sources

- Delebecque CJ, Lindner AB, Silver PA, Aldaye FA. Organization of Intracellular
  Reactions with Rationally Designed RNA Assemblies. *Science* 333, 470-474 (2011).
  [10.1126/science.1206938](https://doi.org/10.1126/science.1206938)
- Delebecque CJ, Silver PA, Lindner AB. Designing and using RNA scaffolds to
  assemble proteins in vivo. *Nature Protocols* 7, 1797-1807 (2012).
  [10.1038/nprot.2012.102](https://doi.org/10.1038/nprot.2012.102)
- Kohli A et al. Auto-evolved Kits for Nucleic Acid Design. [arXiv:2612.13014](https://arxiv.org/abs/2612.13014).
  Code: [apsk14/autokit](https://github.com/apsk14/autokit/)
- Lorenz R et al. ViennaRNA Package 2.0. *Algorithms for Molecular Biology* 6, 26 (2011).
  [10.1186/1748-7188-6-26](https://doi.org/10.1186/1748-7188-6-26)

No article PDFs are redistributed here. Follow the DOIs.
