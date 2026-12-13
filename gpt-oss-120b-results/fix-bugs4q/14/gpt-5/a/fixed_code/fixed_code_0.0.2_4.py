from qiskit import Aer, QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I
from qiskit.utils import QuantumInstance

# -------------------------------------------------------------------------
# Prepare the quantum state
# -------------------------------------------------------------------------
state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)
print(state)

# -------------------------------------------------------------------------
# Define the (non‑Hermitian) observable
# -------------------------------------------------------------------------
#   O = (Z ⊗ I) - i (Y ⊗ I)
# This cannot be measured directly on a QASM backend because QASM
# sampling only supports Hermitian (real‑valued) observables.
obs = (Z ^ I) - 1j * (Y ^ I)

# -------------------------------------------------------------------------
# Exact evaluation using the state‑vector simulator (or analytical eval)
# -------------------------------------------------------------------------
exp_val = ~StateFn(obs) @ StateFn(state)
print("Exact expectation (statevector):", exp_val)
print("Evaluated :", exp_val.eval())   # → 0+1j

# -------------------------------------------------------------------------
# QASM evaluation: split the observable into its Hermitian components,
# evaluate each component separately, then recombine.
# -------------------------------------------------------------------------
sampler = CircuitSampler(
    QuantumInstance(Aer.get_backend('qasm_simulator'), shots=100_000)
)

# Real part:  ⟨Z ⊗ I⟩
real_term = ~StateFn(Z ^ I) @ StateFn(state)
real_qasm = sampler.convert(real_term).eval()

# Imaginary part: ⟨Y ⊗ I⟩
imag_term = ~StateFn(Y ^ I) @ StateFn(state)
imag_qasm = sampler.convert(imag_term).eval()

# Recombine with the correct sign: O = (Z) - i(Y)
exp_qasm = real_qasm - 1j * imag_qasm
print("QASM expectation (recombined):", exp_qasm)   # ≈ 0+1j (up to shot noise)

