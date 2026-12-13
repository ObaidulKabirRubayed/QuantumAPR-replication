from qiskit import Aer, QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I
from qiskit.utils import QuantumInstance

# ----------------------------------------------------------------------
# Prepare the quantum state
# ----------------------------------------------------------------------
state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)

# ----------------------------------------------------------------------
# Define the (non‑Hermitian) observable and decompose it into two Hermitian
# parts.  The expectation value of a complex observable A = A_r - i A_i is
#   ⟨A⟩ = ⟨A_r⟩ - i⟨A_i⟩ .
# Here  A_r = Z ⊗ I  and  A_i = Y ⊗ I .
# ----------------------------------------------------------------------
obs_r = Z ^ I          # Hermitian part (real)
obs_i = Y ^ I          # Hermitian part (imaginary)

# ----------------------------------------------------------------------
# State function representing the prepared circuit
# ----------------------------------------------------------------------
state_fn = StateFn(state)

# ----------------------------------------------------------------------
# Exact (state‑vector) expectation values
# ----------------------------------------------------------------------
exp_r = (~StateFn(obs_r) @ state_fn).eval()
exp_i = (~StateFn(obs_i) @ state_fn).eval()
exp_val_statevector = exp_r - 1j * exp_i

print("State‑vector expectation:", exp_val_statevector)

# ----------------------------------------------------------------------
# QASM‑based estimation using CircuitSampler
# ----------------------------------------------------------------------
sampler = CircuitSampler(
    QuantumInstance(Aer.get_backend('qasm_simulator'), shots=100_000)
)

exp_r_qasm = sampler.convert(~StateFn(obs_r) @ state_fn).eval()
exp_i_qasm = sampler.convert(~StateFn(obs_i) @ state_fn).eval()
exp_val_qasm = exp_r_qasm - 1j * exp_i_qasm

print("QASM expectation (shots=100000):", exp_val_qasm)

