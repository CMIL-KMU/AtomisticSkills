# Peregrine scientific skills

Use the pinned Peregrine checkout and its installed worker. For the multi-head
examples in this guide the verified provider is Peregrine
`049c05d4cc07265d03e37c068e4046d15baa82f6` (PR #47). Earlier pins may lack
the templates. Check `docs/LLM_WORKFLOWS.md`, `docs/WORKFLOW_PREFLIGHT.md`
and the checkout's `AGENTS.md` before planning. Typed preflight validates
metadata. Inspect deferred steps and actual files before execution.

## Ownership and project notes

Peregrine owns numerical training, sampling and torch-sim simulation. These skills
select and compose existing functions; do not add model wrappers or training loops.
For Anvil-managed projects, Anvil is the authority for Project/Campaign/Iteration,
requester, approvals and result lineage; recipes adapt calls and machine submits
and monitors jobs. This managed route uses the existing approved Campaign plan
instead of a competing Markdown/CSV campaign ledger or separate approval ceremony.
Standalone local work remains possible within the user's requested scope.

Project notes should record objective, composition/PBC, labelled data and split
identities, model/task, resource budget, selected skills, acceptance criteria,
results and unresolved decisions. Store project-specific facts in the project,
not in global skills. An exported note is a view of managed state, not its owner.

## Provider discovery and evidence

Read `docs/capabilities.json` from the pinned Peregrine checkout. Its purpose is
`discovery_only`: source existence does not authorize an operation. Evidence is
scoped, including failures and non-convergence. Verify the provider revision,
installed package versions and source/evidence hashes; do not substitute current
main for a frozen worker. Consult `docs/TRAINING.md`, `docs/SAMPLING.md`,
`docs/BIAS.md`, `docs/UQ_CALIBRATION.md` and the cited acceptance documents there.
No global model-support table is duplicated in this repository.

Activate the matching existing Peregrine Conda profile: core, uma, mace, nequip or
sevennet. Names are site-specific; examples use `peregrine-core`/`peregrine-uma`.
Do not assume legacy `fairchem-agent` or `mace-agent` has Peregrine installed.
Do not mutate an environment used by running jobs. GPU execution needs an approved
allocation; choosing a skill does not itself authorize scheduler submission.

CLI `peregrine-train` and public imports are installed interfaces. Commands under
`examples.*` require the pinned source checkout as the working directory; they
are not promised wheel entrypoints. Use `--help` to inspect their actual options.
Examples with preloaded Python variables are API fragments, not complete jobs.
Preserve effective inputs/defaults, seeds, units, model hashes and output identities
using existing provider/recipe receipts; no new skill execution scripts are added.

## Routing

| Need | Skill |
|---|---|
| Dataset audit, training, multi-head replay and PEFT selection | [Training](../.agents/skills/ml-peregrine-training/SKILL.md) |
| Candidate generation and label-budget selection | [Sampling](../.agents/skills/ml-peregrine-sampling/SKILL.md) |
| MD, bias and restart acceptance | [Simulation](../.agents/skills/mat-peregrine-simulation/SKILL.md) |
| Force/energy coverage and transfer | [Calibration](../.agents/skills/ml-peregrine-calibration/SKILL.md) |
| Old/new task tradeoff | [Retention](../.agents/skills/ml-peregrine-retention/SKILL.md) |

Reuse existing benchmark, foundation-selection and diffusion skills for their own
contracts. Upstream model recommendations are not Peregrine support guarantees.
Do not silently exchange native training and Peregrine YAML schemas.

## Stage 2 validation receipt (2026-12-04)

Five skill frontmatters and local links validated. Existing site builder completed.
The random selection example executed in the installed Peregrine core profile;
SimulationSession construction/load signatures matched. Training methods JSON and
calibration/retention CLI help completed. This checks documentation/API integration,
not new MD/training scientific acceptance. No environment was changed.
The repository has no pull-request CI; its existing main workflow builds/deploys
documentation. At this stage machine-validated plans and negative tests were pending.
