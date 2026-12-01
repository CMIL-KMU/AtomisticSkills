"""Exercise the installed sampling provider through the scientific adapter."""
import json

import numpy as np
import pytest

torch = pytest.importorskip("torch")
pytest.importorskip("torch_sim")
pytest.importorskip("peregrine_sampling")
from ase import Atoms
from ase.constraints import FixAtoms
from torch_sim.models.interface import ModelInterface

from src.simulations.peregrine.operations import extended


class HarmonicModel(ModelInterface):
    def __init__(self):
        super().__init__()
        self._device = torch.device("cpu")
        self._dtype = torch.float64
        self._compute_forces = True
        self._compute_stress = False
        self._memory_scales_with = "n_atoms"

    def forward(self, state, **kwargs):
        energy = torch.zeros(state.n_systems, dtype=state.dtype)
        energy.index_add_(0, state.system_idx, state.positions.square().sum(-1) / 2)
        return {"energy": energy, "forces": -state.positions}


def test_sampling_preserves_fixed_atoms_and_publishes_selected_results(tmp_path):
    atoms = Atoms("H2", positions=[[0, 0, 0], [1, 0, 0]], cell=[8, 8, 8])
    atoms.set_constraint(FixAtoms(indices=[0]))
    request = dict(operation="sampling", seed=13, options=dict(
        n_samples=5, stdev=0.05, n_select=2, strategy="random", descriptor=None))
    final, report, checkpoint, selection, ids = extended(
        HarmonicModel(), [atoms], ["seed"], request, tmp_path)
    assert checkpoint is None
    assert len(final) == len(ids) == len(report["observables"]) == 2
    assert json.loads((tmp_path / "selection.json").read_text()) == json.loads(json.dumps(selection))
    assert (tmp_path / "candidates.xyz").is_file()
    for candidate in final:
        np.testing.assert_array_equal(candidate.positions[0], atoms.positions[0])
        assert not np.array_equal(candidate.positions[1], atoms.positions[1])
        assert candidate.constraints[0].get_indices().tolist() == [0]
