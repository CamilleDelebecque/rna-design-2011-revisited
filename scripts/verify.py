#!/usr/bin/env python3
"""
Independent verification of the published D0 folding numbers.

Reads the historical sequence and the two frozen target reconstructions from
data/, recomputes every folding number quoted in README.md, and compares the
result against the published value. Exits non-zero if anything disagrees.

Requires ViennaRNA. Install with:  pip install ViennaRNA
Runtime: well under one second.
"""
import json
import math
import os
import sys

try:
    import RNA
except ImportError:
    sys.exit("ViennaRNA is not installed. Run: pip install ViennaRNA")

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

# Independent-analysis settings used throughout. These are NOT the settings of
# the AutoKit solver's internal judge; see METHODS.md.
TEMPERATURE_C = 37.0
DANGLES = 2

PUBLISHED = {
    "10pair": {"probability_pct": 6.9, "nt_state_error_pct": 3.55},
    "11pair": {"probability_pct": 48.3, "nt_state_error_pct": 2.53},
}

TOLERANCE_PCT = 0.1


def read_fasta(path):
    records, name, chunks = {}, None, []
    with open(path) as handle:
        for line in handle:
            line = line.strip()
            if not line or line.startswith(";"):
                continue
            if line.startswith(">"):
                if name:
                    records[name] = "".join(chunks)
                name, chunks = line[1:].strip(), []
            else:
                chunks.append(line)
    if name:
        records[name] = "".join(chunks)
    return records


def read_target(path):
    with open(path) as handle:
        for line in handle:
            line = line.strip()
            if line and not line.startswith("#"):
                return line
    raise ValueError("no structure line found in %s" % path)


def pair_table(dot_bracket):
    stack, pairs = [], {}
    for index, char in enumerate(dot_bracket, start=1):
        if char == "(":
            stack.append(index)
        elif char == ")":
            opener = stack.pop()
            pairs[opener] = index
            pairs[index] = opener
    return pairs


def main():
    sequences = read_fasta(os.path.join(ROOT, "data", "d0_sequences.fasta"))
    core = sequences["D0_core_105nt"]
    motifs = json.load(open(os.path.join(ROOT, "data", "recognition_motifs.json")))

    failures = []

    def check(label, got, want):
        ok = got == want
        print("  %-46s %s" % (label, "ok" if ok else "MISMATCH"))
        if not ok:
            failures.append("%s: got %r, expected %r" % (label, got, want))

    print("ViennaRNA %s, %.0f C, dangles=%d\n" % (RNA.__version__, TEMPERATURE_C, DANGLES))

    print("Sequence and annotation")
    check("core length is 105 nt", len(core), 105)
    for key in ("MS2", "PP7"):
        spec = motifs[key]["minimal_motif"]
        observed = core[spec["start"] - 1:spec["end"]]
        check("%s motif at %d-%d matches the supplement"
              % (key, spec["start"], spec["end"]), observed, spec["sequence"])
    total = sum(motifs[k]["minimal_motif"]["length"] for k in ("MS2", "PP7"))
    check("minimal recognition motifs total 39 nt", total, motifs["minimal_motif_total_nt"])

    model = RNA.md()
    model.temperature = TEMPERATURE_C
    model.dangles = DANGLES
    fold = RNA.fold_compound(core, model)
    mfe_structure, mfe_energy = fold.mfe()
    fold.exp_params_rescale(mfe_energy)
    _, ensemble_energy = fold.pf()
    bpp = fold.bpp()
    kT = RNA.exp_param(model).kT / 1000.0

    print("\nMinimum free energy fold of the historical sequence")
    print("  %s" % core)
    print("  %s  %.2f kcal/mol" % (mfe_structure, mfe_energy))

    mfe_pairs = pair_table(mfe_structure)
    print()
    check("terminal clamp pairs 1-105 2-104 3-103 4-102",
          [mfe_pairs.get(i) for i in (1, 2, 3, 4)], [105, 104, 103, 102])
    check("MS2 hairpin closes 5-30", mfe_pairs.get(5), 30)
    check("PP7 hairpin closes 42-72", mfe_pairs.get(42), 72)
    check("U31-A100 present, the 11-pair interpretation", mfe_pairs.get(31), 100)

    print("\nExact-target probability and mean nucleotide-state error")
    print("  %-10s %10s %10s %12s %10s" % ("target", "computed", "published", "computed", "published"))

    for name in ("10pair", "11pair"):
        target = read_target(os.path.join(ROOT, "data", "targets", "d0_target_%s.txt" % name))
        if len(target) != len(core):
            failures.append("%s target length %d != sequence length %d"
                            % (name, len(target), len(core)))
            continue
        energy = fold.eval_structure(target)
        probability = math.exp(-(energy - ensemble_energy) / kT) * 100

        pairs = pair_table(target)
        agreement = 0.0
        for position in range(1, len(core) + 1):
            if position in pairs:
                partner = pairs[position]
                agreement += bpp[min(position, partner)][max(position, partner)]
            else:
                paired = sum(bpp[min(position, other)][max(position, other)]
                             for other in range(1, len(core) + 1) if other != position)
                agreement += max(0.0, 1.0 - paired)
        error = (1.0 - agreement / len(core)) * 100

        expected = PUBLISHED[name]
        print("  %-10s %9.2f%% %9.1f%% %11.2f%% %9.2f%%"
              % (name, probability, expected["probability_pct"],
                 error, expected["nt_state_error_pct"]))

        if abs(probability - expected["probability_pct"]) > TOLERANCE_PCT:
            failures.append("%s probability %.2f%% differs from published %.1f%%"
                            % (name, probability, expected["probability_pct"]))
        if abs(error - expected["nt_state_error_pct"]) > TOLERANCE_PCT:
            failures.append("%s nt-state error %.2f%% differs from published %.2f%%"
                            % (name, error, expected["nt_state_error_pct"]))

    print()
    if failures:
        print("FAILED")
        for failure in failures:
            print("  - %s" % failure)
        return 1
    print("All checks passed. Every published folding number reproduced.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
