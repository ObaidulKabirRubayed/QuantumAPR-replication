from qiskit import Aer, QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I
from qiskit.utils import QuantumInstance

# ----------------------------------------------------------------------
# Build the quantum state
# ----------------------------------------------------------------------
state = QuantumCircuit(2)

state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)

# ----------------------------------------------------------------------
# The observable we want is (Z ⊗ I) - 1j*(Y ⊗ I).  This operator is not
# Hermitian, therefore it cannot be measured directly with a QASM
# simulation.  The fix is to split it into its Hermitian components,
# evaluate each part separately (both exactly and by sampling), and
# recombine the results.
# ----------------------------------------------------------------------
obs_real = Z ^ I          # Hermitian part  :  Z ⊗ I
obs_imag = Y ^ I          # Hermitian part  :  Y ⊗ I

# State function representing the circuit
state_fn = StateFn(state)

# ----------------------------------------------------------------------
# Exact (state‑vector) evaluation
# ----------------------------------------------------------------------
exp_real_exact = (~StateFn(obs_real) @ state_fn).eval()
exp_imag_exact = (~StateFn(obs_imag) @ state_fn).eval()
exp_exact = exp_real_exact - 1j * exp_imag_exact
print("Exact (statevector) expectation:", exp_exact)   # -> 0+1j

# ----------------------------------------------------------------------
# QASM (sampling) evaluation
# ----------------------------------------------------------------------
quantum_instance = QuantumInstance(
    backend=Aer.get_backend('qasm_simulator'),
    shots=100_000,
)

sampler = CircuitSampler(quantum_instance)

exp_real_qasm = sampler.convert(~StateFn(obs_real) @ state_fn).eval()
exp_imag_qasm = sampler.convert(~StateFn(obs_imag) @ state_fn).eval()
exp_qasm = exp_real_qasm - 1j * exp_imag_qasm
print("QASM expectation:", exp_qasm)                  # -> ≈0+1j (up to shot noise)

