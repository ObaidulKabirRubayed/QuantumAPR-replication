from qiskit import Aer, QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I
from qiskit.utils import QuantumInstance

# ---------------------------------------------------------------------------
# Build the 2‑qubit state
# ---------------------------------------------------------------------------
state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)

# ---------------------------------------------------------------------------
# Observable: (Z ⊗ I) – i·(Y ⊗ I)
# Since the observable is non‑Hermitian we treat the two Hermitian parts
# separately (Z⊗I and Y⊗I) and later combine their expectation values.
# ---------------------------------------------------------------------------
obs_z = Z ^ I          # Hermitian part 1
obs_y = Y ^ I          # Hermitian part 2

# State function for the prepared circuit
psi = StateFn(state)

# ---------------------------------------------------------------------------
# Exact (statevector) expectation values
# ---------------------------------------------------------------------------
exp_z = (~StateFn(obs_z) @ psi).eval()
exp_y = (~StateFn(obs_y) @ psi).eval()
exp_val = exp_z - 1j * exp_y
print('Eval ', exp_val)               # should be 0+1j

# ---------------------------------------------------------------------------
# QASM‑based estimation (only works for Hermitian operators)
# ---------------------------------------------------------------------------
quantum_instance = QuantumInstance(
    backend=Aer.get_backend('qasm_simulator'),
    shots=100_000
)
sampler = CircuitSampler(quantum_instance)

exp_z_qasm = sampler.convert(~StateFn(obs_z) @ psi).eval()
exp_y_qasm = sampler.convert(~StateFn(obs_y) @ psi).eval()
exp_qasm = exp_z_qasm - 1j * exp_y_qasm
print('Qasm ', exp_qasm)               # should match the exact value up to sampling noise

