---
name: ml-peregrine-calibration
description: Assess energy and force uncertainty coverage and transfer for a Peregrine ensemble.
category: machine-learning
---

# ml-peregrine-calibration

## Goal
Assess energy and force uncertainty coverage and transfer for a Peregrine ensemble.

## Instructions

Read the [shared provider and execution contract](../../../docs/peregrine-skills.md) before execution.

1. Start from frozen independently initialized/fine-tuned ensemble members and disjoint train, validation, calibration and test identities. Verify the actual checkpoint hashes differ. Same-foundation models can have strongly correlated errors even with different seeds.
2. Keep the same physical target and head convention across members. Different replay and target heads with different DFT references cannot form a calibrated ensemble. Evaluate each member on identical ordered structures with the existing Peregrine evaluation example. Retain atom counts, reference labels, prediction arrays, model identity and dataset hashes.
3. From a pinned Peregrine checkout inspect the existing reporting entrypoint before supplying the prediction directories and split manifest:

```bash
# Env: activated Peregrine model profile
python -m examples.training.evaluation.ensemble_report --help
```

4. Select energy, forces or both explicitly; the CLI defaults to energy. Force calibration uses the maximum standardized component residual per structure. Choose scale/floor policy before calibration, use calibration only for the quantile and preserve test for evaluation.
5. Report structure coverage, component coverage, interval widths, ranking usefulness and condition shift separately. See [committee uncertainty](../ml-committee-uncertainty/SKILL.md) for committee construction, but do not interpret raw disagreement as a calibrated probability.

## Constraints

Cold-to-warm TM23 coverage failed despite encouraging within-condition coverage. Correlated trajectories and unknown pretraining overlap limit interpretation. A validation floor may yield constant-width intervals with no ranking value. Calibration neither improves the mean potential nor guarantees safe out-of-domain MD.

## References

Use the pinned provider documentation and scoped evidence described in the
[shared contract](../../../docs/peregrine-skills.md); installed APIs and checkout examples are distinct.

---

**Author:** Hoje Chun
**Contact:** [GitHub @hojechun](https://github.com/hojechun)
