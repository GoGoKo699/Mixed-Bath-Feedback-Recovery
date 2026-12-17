# Verification

Run the deterministic numerical checks from the repository root with Python 3 and NumPy:

```sh
python -m pip install -r verification/requirements.txt
python verification/verify_mixed_bath_feedback.py
python verification/verify_rank_frontier.py
python verification/verify_witness_counterexample.py
```

The [physical-bath verifier](verify_mixed_bath_feedback.py) independently contracts the partial-SWAP collision and checks the normalized Choi fidelity of the attaining bath, purifier, separable and joint protocols against the closed-form values. It also samples product effects to test the trace-norm formula. Expected output: 360 direct fidelity checks and 900 random product-effect checks; maximum direct discrepancy at floating-point roundoff.

The [rank-frontier verifier](verify_rank_frontier.py) checks 2,156 pointwise achieving seeds, 2,695 randomized pointwise inequalities, 45 complete finite frames containing 31,445 effects, 135 independent physical collision contractions, and 5,525 monotonicity, inverse-budget and crossover cases. It checks numerical POVM completeness and the detector rank explicitly.

The [witness counterexample verifier](verify_witness_counterexample.py) independently builds the four-dimensional physical collision and signed-swap unitary feedback, checks trace preservation and unitality, and reproduces the negative partial-transpose witness despite fidelity below the fixed-overlap benchmark.

The checks are finite-grid numerical evidence, not a substitute for the analytic converses. See [physical bath](../research/physical-bath.md) and [detector frontier](../research/detector-frontier.md) for proofs and [consequences](../research/consequences.md) for interpretation. There is no empirical claim about experimental devices.

[Return to overview](../README.md).
