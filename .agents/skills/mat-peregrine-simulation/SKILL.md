---
name: mat-peregrine-simulation
description: Plan and run restartable Peregrine torch-sim dynamics with explicit physical acceptance criteria.
category: materials
---

# mat-peregrine-simulation

## Goal
Plan and run restartable Peregrine torch-sim dynamics with explicit physical acceptance criteria.

## Instructions

Read the [shared provider and execution contract](../../../docs/peregrine-skills.md) before execution.

1. Record structure/PBC, model artifact hash and task, ensemble, timestep, temperature/pressure, duration, constraints and reporting interval. Relax if appropriate. Check force/stress capability before choosing NPT; vacuum cells do not establish bulk pressure behaviour.
2. Use `peregrine_sim.simulation.session.SimulationSession`. Given an already loaded compatible `model`, ASE `atoms`, and immutable `model_identity`, this is the existing API (not a standalone model-loading script):

```python
# Env: activated Peregrine model profile
from peregrine_sim.simulation.session import SimulationSession
session = SimulationSession(model, atoms, model_id=model_identity,
                            mode="nvt_langevin", temperature=300.0,
                            timestep=0.0005, seed=17)
session.run(100)
session.save("restart.pt")
continued = SimulationSession.load("restart.pt", model, model_id=model_identity)
```

3. Run a short validation before production. Check finite forces, minimum distances, temperature and appropriate energy diagnostics. NVE energy drift and NVT thermostat energy exchange require different criteria. Save/report physical and bias energies separately.
4. For enhanced sampling use existing bias/CV APIs and their checkpoint identities. Check descriptor gradients, strain/stress support for NPT, reference caches and deposition history. Do not evaluate a stateful bias extra times merely for reporting.
5. Retain trajectory, restart state, effective settings and acceptance evidence. Use [diffusion analysis](../mat-diffusion-analysis/SKILL.md) for transport; assess diffusion regime and uncertainty before Arrhenius fitting.

## Constraints

A short smoke run is not equilibration or free-energy convergence. Existing 20 ps MACE/Symmetrix acceptance is bounded to its tested system. Information-biased UMA NPT has short integration evidence only. Simulation uses torch-sim; ASE is the structure/calculator boundary.

## References

Use the pinned provider documentation and scoped evidence described in the
[shared contract](../../../docs/peregrine-skills.md); installed APIs and checkout examples are distinct.

---

**Author:** Hoje Chun
**Contact:** [GitHub @hojechun](https://github.com/hojechun)
