---
name: ml-peregrine-training
description: Train or fine-tune a Peregrine MLIP, including native MACE replay and multi-head foundation transfer.
category: machine-learning
---

# ml-peregrine-training

## Goal
Train or fine-tune a Peregrine MLIP with fixed dataset splits and explicit parameter coverage.

## Instructions

Read the [shared provider and execution contract](../../../docs/peregrine-skills.md) before execution.

1. Record dataset identity, energy/force/stress units, DFT method, species, PBC and model task/head. Split by independent trajectory or source before selection. Keep validation, calibration and test out of training and replay.
2. Consult the provider capability inventory and choose the matching Conda profile. Use the existing Peregrine YAML schema; do not translate MACE/FAIRChem native configs by renaming fields. Inspect actual trainable parameters before choosing full, frozen, selective or LoRA training.
3. Use the decision table in Peregrine's `docs/LLM_WORKFLOWS.md` and the matching `examples/training/` template. Confirm the provider revision exposes the requested behavior. For managed runs confirm the recipe accepts those fields before submission.

   - For a single-head ScaleShiftMACE that needs native replay and export, start from `11_mace_replay.yaml`. Verify both initial heads against the parent before changing target E0. Keep the original head order.
   - For newly initialized invariant heads on pretrained features, start from `12_foundation_transfer.yaml`. Leave `inference_head` unset for training. With per-fidelity references, match each source's head and fidelity. The starting predictions need independent validation.
   - Choose `10_nequip_multihead.yaml` only for joint native and P2Net supervision on the same labels.

4. For 11 or 12, resolve `base_replay.yaml` relative to the child template. Verify labelled replay and target train/validation inputs, per-head loss weights and separate holdouts. Preserve the resolved configuration and backbone identity. Run the following from the pinned checkout with the selected profile activated and a prepared `config.yaml`.

```bash
# Env: activated Peregrine model profile (for example peregrine-uma)
peregrine-train methods --json
# Optional for PEFT. With method=none this previews hypothetical LoRA coverage.
peregrine-train peft-report config.yaml
peregrine-train config.yaml --output potential.pt
```

5. Select epochs and hyperparameters using validation only. Check `python -m examples.training.evaluation.evaluate --help`. For replay and target, evaluate the frozen choice once on each independent test set with its matching `--head`, `--dtype` and a fresh `--output` directory. Retain metrics, predictions, seed and checkpoint hash. Separate a functional smoke test from a retention study.
6. Use `--resume-from last.ckpt` only for same-task optimizer continuation. Use `--init-weights old.pt` with a compatible architecture and head ordering to start a fresh optimizer. Template 11 expands its parent from the configured backbone checkpoint. Consult [retention](../ml-peregrine-retention/SKILL.md) before calling the latter continual learning.

## Constraints

A nonzero LoRA parameter count does not establish useful architecture coverage. Model/profile support and force-training higher derivatives must be checked. Reuse existing benchmark and native finetuning skills for their own backends; do not compare predictions with inconsistent energy references.

## References

Use the pinned provider documentation and scoped evidence described in the
[shared contract](../../../docs/peregrine-skills.md); installed APIs and checkout examples are distinct.

---

**Author:** Hoje Chun
**Contact:** [GitHub @hojechun](https://github.com/hojechun)
