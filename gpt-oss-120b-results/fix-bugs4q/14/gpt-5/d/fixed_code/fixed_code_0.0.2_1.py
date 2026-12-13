from qiskit import Aer, QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I
from qiskit.utils import QuantumInstance

# ----------------------------------------------------------------------
# Build the circuit preparing the state
# ----------------------------------------------------------------------
state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)
print(state)

# ----------------------------------------------------------------------
# Define the (non‑Hermitian) observable O = (Z ⊗ I) - i (Y ⊗ I)
# It is split into two Hermitian pieces so that expectation values can be
# obtained on a QASM (shot‑based) backend.
# ----------------------------------------------------------------------
obs_z = Z ^ I          # Hermitian part  (Z ⊗ I)
obs_y = Y ^ I          # Hermitian part  (Y ⊗ I)

# State function representing the prepared state
state_fn = StateFn(state)

# ----------------------------------------------------------------------
# Exact (state‑vector) expectation value
# ----------------------------------------------------------------------
exp_z_exact = (~StateFn(obs_z) @ state_fn).eval()
exp_y_exact = (~StateFn(obs_y) @ state_fn).eval()
exp_val_exact = exp_z_exact - 1j * exp_y_exact
print("Eval ", exp_val_exact)          # → 0+1j (exact)

# ----------------------------------------------------------------------
# Shot‑based expectation value using the QASM simulator
# ----------------------------------------------------------------------
backend = Aer.get_backend('qasm_simulator')
quantum_instance = QuantumInstance(backend, shots=100_000)
sampler = CircuitSampler(quantum_instance)

exp_z_qasm = sampler.convert(~StateFn(obs_z) @ state_fn).eval()
exp_y_qasm = sampler.convert(~StateFn(obs_y) @ state_fn).eval()
exp_val_qasm = exp_z_qasm - 1j * exp_y_qasm
print("Qasm ", exp_val_qasm)           # ≈ 0+1j, up to shot noise

