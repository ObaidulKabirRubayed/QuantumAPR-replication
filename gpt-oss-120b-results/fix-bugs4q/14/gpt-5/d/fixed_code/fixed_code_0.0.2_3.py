from qiskit import Aer, QuantumCircuit
from qiskit.utils import QuantumInstance
from qiskit.opflow import StateFn, Z, Y, I, CircuitSampler


def main():
    """
    Build the circuit, compute the exact expectation value using the state‑vector
    simulator and compute the same quantity with a QASM‑based sampler.
    The observable (Z ⊗ I) − i (Y ⊗ I) is non‑Hermitian, therefore it must be split
    into its Hermitian components before it can be evaluated with a sampler that
    measures only Hermitian operators.
    """
    # -----------------------------------------------------------------------
    # 1️⃣  Prepare the quantum state
    # -----------------------------------------------------------------------
    state = QuantumCircuit(2)
    state.h(1)
    state.sdg(1)
    state.cz(0, 1)
    state.h(1)

    # -----------------------------------------------------------------------
    # 2️⃣  Define the (non‑Hermitian) observable
    # -----------------------------------------------------------------------
    #   (Z ⊗ I) - i (Y ⊗ I)
    obs = (Z ^ I) - 1j * (Y ^ I)

    # -----------------------------------------------------------------------
    # 3️⃣  Exact expectation value using the state‑vector backend
    # -----------------------------------------------------------------------
    statefn = StateFn(state)
    exact_exp = (~StateFn(obs) @ statefn).eval()
    print("Exact expectation (statevector):", exact_exp)

    # -----------------------------------------------------------------------
    # 4️⃣  QASM‑based expectation value
    # -----------------------------------------------------------------------
    # A sampler can only handle Hermitian operators, so we evaluate the real
    # and imaginary parts separately and recombine them.
    qi = QuantumInstance(Aer.get_backend("aer_simulator"), shots=100_000)
    sampler = CircuitSampler(qi)

    # Real part  ⟨Z ⊗ I⟩
    real_part = (~StateFn(Z ^ I) @ statefn)
    real_exp = sampler.convert(real_part).eval()

    # Imaginary part ⟨Y ⊗ I⟩
    imag_part = (~StateFn(Y ^ I) @ statefn)
    imag_exp = sampler.convert(imag_part).eval()

    # Combine the two Hermitian results to reconstruct the complex value.
    qasm_exp = real_exp - 1j * imag_exp
    print("QASM expectation (decomposed):", qasm_exp)

    return exact_exp, qasm_exp


if __name__ == "__main__":
    exact, qasm = main()

