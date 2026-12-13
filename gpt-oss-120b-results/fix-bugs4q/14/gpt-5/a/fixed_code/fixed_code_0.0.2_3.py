from qiskit import Aer, QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I
from qiskit.utils import QuantumInstance

# Build the quantum state
state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)
print(state)

# Define the two Hermitian components of the observable
obs_z = Z ^ I          # Z on qubit 0
obs_y = Y ^ I          # Y on qubit 0

# ---- Analytic (statevector) expectation values ----
# ⟨ψ|Z|ψ⟩
exp_z = (~StateFn(obs_z) @ StateFn(state)).eval()
# ⟨ψ|Y|ψ⟩
exp_y = (~StateFn(obs_y) @ StateFn(state)).eval()

# Combine the two parts to obtain the expectation of (Z - iY)
exp_val = exp_z - 1j * exp_y
print("Analytic expectation:", exp_val)

# ---- QASM (sampling) expectation values ----
backend = Aer.get_backend('qasm_simulator')
quantum_instance = QuantumInstance(backend, shots=100_000)
sampler = CircuitSampler(quantum_instance)

# Sample ⟨Z⟩
exp_z_q = sampler.convert(~StateFn(obs_z) @ StateFn(state)).eval()
# Sample ⟨Y⟩
exp_y_q = sampler.convert(~StateFn(obs_y) @ StateFn(state)).eval()

# Combine the sampled results
exp_val_q = exp_z_q - 1j * exp_y_q
print("QASM expectation (sampled):", exp_val_q)

