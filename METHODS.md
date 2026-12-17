# Methods

All coordinates are 1-based and inclusive.

## Design runs

Released AutoKit `solver_a`, used without modifying its code, pinned to commit
`684176e65bda7d806e39fd7598463ac335d95e1e` of
[apsk14/autokit](https://github.com/apsk14/autokit/).

The run executed the already released, LLM-evolved algorithm locally. It did
not invoke a language model to design each candidate sequence and made no
external service calls. "AI-evolved" describes how the search algorithm was
produced, not what ran during these experiments.

Solver-internal judge: ViennaRNA 1.8.5, 37 °C, `dangles=1`, GU pairs and lonely
pairs allowed.

Three seeds per group (0, 1, 2), a 30-second cap, one core. Candidates were
initialized independently. The historical sequence supplied locked nucleotides
only and was never used as a warm start.

Reported solver-call durations are below 0.05 seconds. They exclude interpreter
startup and all subsequent verification, so they are not a fair algorithm
benchmark. Six of nine AutoKit runs solved on a canonical seed, two on a
target-energy seed, and one through a bounded inverse walk. This was an easy
instance.

## Sequence constraints

- Shape-only group: the initial GGG fixed, three nucleotides.
- Constrained group: the initial GGG plus both complete binding hairpins fixed,
  60 nucleotides, leaving 45 mutable positions.

Minimal recognition motifs (MS2 11-24, PP7 45-69) total 39 nucleotides. The
complete hairpins (5-30 and 42-72) are a different and larger measure. Across
the larger hairpins the shape-only candidates changed 42 to 44 bases. Do not
mix the two counts.

## Independent analysis

ViennaRNA 2.8.0, 37 °C. Minimum free energy checks used both `dangles=1` and
`dangles=2`. Ensemble calculations used `dangles=2` throughout, for exact-target
probabilities and target energies alike. `scripts/verify.py` uses `dangles=2`.

Exact-target probability is `exp(-(E(target) - F) / kT)` where `F` is the
ensemble free energy from the partition function.

Mean nucleotide-state error is computed from the base-pair probability matrix.
For each position the probability of the state the target specifies is taken
(the pairing probability with the specified partner, or one minus the total
pairing probability where the target leaves it unpaired), averaged over all
105 positions, and subtracted from one.

Both quantities are properties of an RNA-only equilibrium model at 37 °C. They
are not measured folding yields in cells, and not fractions of misfolded
molecules.

## Encoded context

Restoring the 48 encoded downstream nucleotides shifted the predicted terminal
clamp of every main constrained candidate from pairs 1-105, 2-104, 3-103, 4-102
to 1-106, 2-105, 3-104, 4-103. Both complete binding hairpins retained their
intended minimum free energy pairs. The original sequence retained its 11-pair
core structure in the same calculation.

The candidates were optimized as isolated 105-nucleotide cores, so they were
never scored for stability in the longer transcript. This local register shift
is a model result, not a predicted collapse of the scaffold and not a measured
loss of function.

The 153-nucleotide boundary is documentary, taken from the DNA cassette. The
mature intracellular 3' endpoint was not measured in the available record.

## Retained failure

One legacy RNAinverse run reported an internal distance of zero but failed
independent validation, at base-pair distance 7 with a target energy gap of
6.6 kcal/mol. Inspection of the source supports a lock-handling explanation in
paired mutations. That explanation was not confirmed with a new instrumented
run. The run is retained as a failure rather than discarded.

A zero energy gap is not the same as exact structure identity when two
structures tie in evaluated energy. Under the solver's internal judge the two
target reconstructions have equal evaluated energy for the original sequence,
so exact returned structure matching distinguishes them even when the energy
gap is zero.

## Production

The replay was carried out with AI assistance. The questions, the two target
reconstructions and the constraint sets were specified first and frozen before
any optimization was run. Released code was executed without modification.
Outputs were verified independently under a different ViennaRNA version.
`scripts/verify.py` reproduces the folding numbers from the sequence alone.
