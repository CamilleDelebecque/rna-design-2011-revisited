# Provenance

Every sequence, coordinate and number in this repository, and where it came from.

## Sequences

`data/d0_sequences.fasta` is transcribed from the sequence table of the
Supporting Online Material of the 2011 Science paper, printed page S13. The same
cassette is repeated in the author's thesis. The transcription was checked
against both.

`scripts/verify.py` independently confirms that the MS2 and PP7 minimal motifs
at positions 11-24 and 45-69 match the aptamer sequences the supplement lists
separately, which is a check on the transcription.

## A filename trap

The supplement file is commonly distributed as `1204381-delebecque-som.pdf`.
The verified title-page DOI of the article is `10.1126/science.1206938`. Do not
propagate the filename digits as the article's DOI.

## Targets

The two files in `data/targets/` are reconstructions from the published
secondary-structure drawings, not recovered digital design inputs and not
experimentally solved structures.

- The published drawing supports ten central spacer pairs.
- The Nature Protocols figure caption specifies eleven.
- The two differ only by the U31-A100 pair.

Both were frozen before any optimization was run. Keeping both, rather than
choosing one, is why the sensitivity in README section 3 is visible at all.

## Protein interfaces

The reference complexes named in `data/recognition_motifs.json`, PDB 6MSF for
MS2 and PDB 2QUX for PP7, both predate the 2011 work. They are listed as
anchors for any future modelling of the bound complex. Citing them here is not
a new finding.

The original ferredoxin fusion carried a tandem MS2 dimer, and the original
gel-shift interpretation was approximately one ferredoxin fusion and two
hydrogenase fusions per D0 scaffold, not a simple one-protein-per-site
arrangement. Intracellular occupancy was not resolved.

## What the original experiments established

The 2011 study provides evidence for RNA-mediated protein recruitment, extended
assemblies, sequence-dependent assembly, and altered functional output. The
evidence includes AFM, transmission electron microscopy of cells carrying a
genetically encoded gold-cluster tag, assembly-disrupting controls, and controls
addressing whether assembly occurred before or after lysis.

It does not resolve every intracellular conformation, protein occupancy, enzyme
orientation, or the time-resolved order of events during assembly. The
gel-shift experiment labelled in vivo used cell lysates. GFP complementation
reports functional proximity, not an atomic-structure census.

Construct-specific numbers matter. D0 gave a 4.0 ± 1.3-fold increase in hydrogen
output, SEM, relative to the unscaffolded system. The 11-fold and 48-fold
results belong to D1 and D2.

## Not included

- No article PDFs. The papers are under publisher copyright. Follow the DOIs in
  README.md.
- No original plasmid, synthesis or sequencing records. The original pCJDD2
  construct file is not currently available to the author.
- No D1 or D2 material. A documented discrepancy between the published d2″
  cassette sequence and the assembly arms drawn in supplementary Figure S4
  remains unresolved without original construct evidence. Publishing D1/D2
  reconstructions here would mean guessing at a historical construct.
- No raw AutoKit solver outputs yet. `results/autokit_summary.csv` is
  transcribed from the replay report. The full package, with per-seed outputs,
  execution status and SHA-256 manifests, is held separately.
