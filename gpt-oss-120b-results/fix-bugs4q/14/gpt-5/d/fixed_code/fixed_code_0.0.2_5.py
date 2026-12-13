from qiskit import Aer, QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I
from qiskit.utils import QuantumInstance

# ----------------------------------------------------------------------
# Build the circuit that prepares the quantum state
# ----------------------------------------------------------------------
state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)

# ----------------------------------------------------------------------
# Define the (non‑Hermitian) observable:  (Z ⊗ I)  -  i (Y ⊗ I)
# ----------------------------------------------------------------------
observable = (Z ^ I) - 1j * (Y ^ I)

# ----------------------------------------------------------------------
# Expectation value using the state‑vector (exact) method
# ----------------------------------------------------------------------
# This works even for a non‑Hermitian observable because the `eval()`
# routine evaluates the linear functional directly.
exact_exp_val = (~StateFn(observable) @ StateFn(state)).eval()
print("Exact (statevector) expectation value:", exact_exp_val)

# ----------------------------------------------------------------------
# Expectation value using the QASM sampler
# ----------------------------------------------------------------------
# A QASM measurement can only handle Hermitian operators.  We therefore
# decompose the observable into its two Hermitian components, evaluate each
# separately with the sampler, and recombine the results.
sampler = CircuitSampler(
    QuantumInstance(Aer.get_backend("qasm_simulator"), shots=100_000)
)

# Hermitian parts
obs_z = Z ^ I          # Hermitian
obs_y = Y ^ I          # Hermitian

# Expectation values of the Hermitian parts (real numbers)
z_exp = sampler.convert(~StateFn(obs_z) @ StateFn(state)).eval()
y_exp = sampler.convert(~StateFn(obs_y) @ StateFn(state)).eval()

# Reconstruct the expectation of the original (non‑Hermitian) observable
qasm_exp_val = z_exp - 1j * y_exp
print("QASM‑based expectation value:", qasm_exp_val)

