from qiskit import Aer, QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I
from qiskit.utils import QuantumInstance

# ----------------------------------------------------------------------
# Build the 2‑qubit state
# ----------------------------------------------------------------------
state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)
print(state)

# ----------------------------------------------------------------------
# Define the (non‑Hermitian) observable  O = Z⊗I - i·Y⊗I
# We split it into two Hermitian pieces:
#   O_real = Z⊗I          (real part)
#   O_imag = Y⊗I          (imaginary part, multiplied by -i later)
# ----------------------------------------------------------------------
obs_real = Z ^ I          # Z ⊗ I
obs_imag = Y ^ I          # Y ⊗ I

# ----------------------------------------------------------------------
# Expectation value using the state‑vector (exact) evaluator
# ----------------------------------------------------------------------
#   ⟨O⟩ = ⟨state| O_real |state⟩  -  i·⟨state| O_imag |state⟩
exp_val_exact = (
    (~StateFn(obs_real) @ StateFn(state))
    - 1j * (~StateFn(obs_imag) @ StateFn(state))
)

print("Exact (state‑vector) expectation:", exp_val_exact)
print("Exact .eval() =", exp_val_exact.eval())

# ----------------------------------------------------------------------
# Expectation value using a QASM‑based sampler
# ----------------------------------------------------------------------
# The sampler can only handle Hermitian operators, so we evaluate each
# Hermitian piece separately and recombine the results.
sampler = CircuitSampler(
    QuantumInstance(Aer.get_backend('qasm_simulator'), shots=100_000)
)

# Real part (⟨Z⊗I⟩)
real_qasm = sampler.convert(~StateFn(obs_real) @ StateFn(state)).eval()

# Imaginary part (⟨Y⊗I⟩)
imag_qasm = sampler.convert(~StateFn(obs_imag) @ StateFn(state)).eval()

# Recombine with the -i factor
exp_val_qasm = real_qasm - 1j * imag_qasm

print("QASM‑based expectation (recombined):", exp_val_qasm)

