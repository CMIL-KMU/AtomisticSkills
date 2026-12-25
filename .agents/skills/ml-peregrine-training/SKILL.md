---
name: ml-peregrine-training
description: Train or fine-tune a Peregrine MLIP with fixed dataset splits and explicit parameter coverage.
category: machine-learning
---

# ml-peregrine-training

## Goal
Train or fine-tune a Peregrine MLIP with fixed dataset splits and explicit parameter coverage.

## Instructions

Read the [shared provider and execution contract](../../../docs/peregrine-skills.md) before execution.

1. Record dataset identity, energy/force/stress units, DFT method, species, PBC and model task/head. Split by independent trajectory or source before selection. Keep validation, calibration and test out of training and replay.
2. Consult the provider capability inventory and choose the matching Conda profile. Use the existing Peregrine YAML schema; do not translate MACE/FAIRChem native configs by renaming fields. Inspect actual trainable parameters before choosing full, frozen, selective or LoRA training.
3. Run the commands below from the pinned Peregrine checkout with the selected profile activated. `config.yaml` must already describe the labelled dataset and model. For managed execution, first verify that an approved recipe supports the requested configuration.

```bash
# Env: activated Peregrine model profile (for example peregrine-uma)
peregrine-train methods --json
# Optional PEFT check. With method=none this previews hypothetical LoRA coverage.
peregrine-train peft-report config.yaml
peregrine-train config.yaml --output potential.pt
```

4. Select epochs and hyperparameters using validation only. Inspect `python -m examples.training.evaluation.evaluate --help` and evaluate the frozen choice once on test. Match the model precision and output head to the reference labels. Retain effective config, seed, checkpoint hash, metrics and predictions.
5. Use `--resume-from last.ckpt` only for same-task optimizer continuation. Use `--init-weights old.pt` with a compatible architecture to start a fresh optimizer. Consult [retention](../ml-peregrine-retention/SKILL.md) before calling the latter continual learning.

## Constraints

A nonzero LoRA parameter count does not establish useful architecture coverage. Model/profile support and force-training higher derivatives must be checked. Reuse existing benchmark and native finetuning skills for their own backends; do not compare predictions with inconsistent energy references.

## References

Use the pinned provider documentation and scoped evidence described in the
[shared contract](../../../docs/peregrine-skills.md); installed APIs and checkout examples are distinct.

---

**Author:** Hoje Chun
**Contact:** [GitHub @hojechun](https://github.com/hojechun)
