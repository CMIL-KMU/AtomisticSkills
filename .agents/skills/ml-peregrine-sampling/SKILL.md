---
name: ml-peregrine-sampling
description: Generate and select atomistic training candidates with Peregrine while preserving labels and split identity.
category: machine-learning
---

# ml-peregrine-sampling

## Goal
Generate and select atomistic training candidates with Peregrine while preserving labels and split identity.

## Instructions

Read the [shared provider and execution contract](../../../docs/peregrine-skills.md) before execution.

1. Decide whether the input is a labelled training pool or unlabelled structures. Record stable candidate identities and the sampling budget; freeze held-out splits first.
2. Reuse `peregrine_sampling.generators` for rattling, normal modes, adversarial, MD or enhanced-sampling generation. For MD record ensemble, seed, burn-in and stride; timestep is picoseconds (0.001 ps = 1 fs). Generated geometries are not DFT labels and are not full restart states.
3. Reuse the public selection interface. This minimal CPU example requires no model:

```python
# Env: activated peregrine-core profile
from peregrine_sampling.selectors import select_indices
selection = select_indices(["candidate-a", "candidate-b", "candidate-c"],
                           n_select=2, strategy="random", seed=17)
print(selection.indices, selection.reasons)
```

4. For FPS/novelty supply aligned descriptors; for MSC inspect `compress_structures` and its atomic-descriptor contract. Record provider identity, species handling, bandwidth, level/reduction and selection reasons. Conditions filter eligibility before selection.
5. Route unlabelled selections to an explicit labelling step before training. Compare random and MSC at the same label budget, split, optimizer budget and seeds. Report energy and force independently.

## Constraints

Current In/O evidence shows no uniform MSC advantage. A novelty score is not a calibrated error probability. Do not use calibration/test labels to choose descriptors or acquisition thresholds. Full-Hessian normal modes can be expensive; unsupported Lanczos is not a fallback.

## References

Use the pinned provider documentation and scoped evidence described in the
[shared contract](../../../docs/peregrine-skills.md); installed APIs and checkout examples are distinct.

---

**Author:** Hoje Chun
**Contact:** [GitHub @hojechun](https://github.com/hojechun)
