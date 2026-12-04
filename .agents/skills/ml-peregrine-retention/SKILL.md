---
name: ml-peregrine-retention
description: Evaluate old and new task accuracy during Peregrine continual fine-tuning.
category: machine-learning
---

# ml-peregrine-retention

## Goal
Evaluate old and new task accuracy during Peregrine continual fine-tuning.

## Instructions

Read the [shared provider and execution contract](../../../docs/peregrine-skills.md) before execution.

1. Define old and new tasks with separate fit and held-out data. Record the initial old/new errors before adapting. If only one real task is available, label synthetic domain tests as synthetic evidence.
2. Compare vanilla new-task initialization, replay and supported regularizers using identical optimizer-step budgets and multiple seeds. Fisher estimation and replay must not consume either task test split. Use the public training API and existing retention pilot rather than a second trainer.
3. The existing synthetic acceptance example is discoverable from the pinned Peregrine checkout:

```bash
# Env: activated peregrine-core profile
python -m examples.training.continual.retention_pilot --help
```

4. Use `--init-weights` for the new task; same-task `--resume-from` restores optimizer state and answers a different question. Ensure Fisher calculation includes force-related parameter gradients when force retention is the objective.
5. Retain before/after old and new energy/force errors, error increases, budgets, seeds and regularizer settings. Report a tradeoff rather than declaring retention from only the new-task error.

## Constraints

Replay mitigated force forgetting in the synthetic pilot but joint energy/force retention was not established. Fixed EWC did not improve on replay there. Real-task retention still needs independent task data; no universal lambda or replay ratio is prescribed.

## References

Use the pinned provider documentation and scoped evidence described in the
[shared contract](../../../docs/peregrine-skills.md); installed APIs and checkout examples are distinct.

---

**Author:** Hoje Chun
**Contact:** [GitHub @hojechun](https://github.com/hojechun)
