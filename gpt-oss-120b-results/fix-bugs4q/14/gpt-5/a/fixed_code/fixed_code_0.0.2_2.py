from qiskit import Aer, QuantumCircuit
from qiskit.utils import QuantumInstance
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I

# ----------------------------------------------------------------------
# Build the quantum state
# ----------------------------------------------------------------------
state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)

print(state)

# ----------------------------------------------------------------------
# Define the (non‑Hermitian) observable as a linear combination of two
# Hermitian observables: Z and Y.
# ----------------------------------------------------------------------
# The observable is   O = (Z ⊗ I) - 1j * (Y ⊗ I)
# Since O is not Hermitian, we cannot sample it directly with
# CircuitSampler (which expects a Hermitian operator).  Instead we
# evaluate the two Hermitian components separately and combine the
# results classically.
obs_z = Z ^ I          # Hermitian
obs_y = Y ^ I          # Hermitian

# ----------------------------------------------------------------------
# Exact (statevector) evaluation using the Opflow primitives
# ----------------------------------------------------------------------
exp_z = (~StateFn(obs_z)) @ StateFn(state)   # ⟨ψ| Z⊗I |ψ⟩
exp_y = (~StateFn(obs_y)) @ StateFn(state)   # ⟨ψ| Y⊗I |ψ⟩

exp_val_exact = exp_z.eval() - 1j * exp_y.eval()
print("Exact (statevector) expectation value:", exp_val_exact)

# ----------------------------------------------------------------------
# QASM (sampling) evaluation – we must sample the Hermitian pieces
# separately and then combine them.
# ----------------------------------------------------------------------
backend = Aer.get_backend('qasm_simulator')
quantum_instance = QuantumInstance(backend, shots=100_000)
sampler = CircuitSampler(quantum_instance)

exp_z_qasm = sampler.convert(exp_z).eval()
exp_y_qasm = sampler.convert(exp_y).eval()

exp_val_qasm = exp_z_qasm - 1j * exp_y_qasm
print("QASM (sampled) expectation value:", exp_val_qasm)

