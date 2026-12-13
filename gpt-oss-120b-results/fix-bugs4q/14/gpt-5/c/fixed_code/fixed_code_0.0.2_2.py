from qiskit import Aer, QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I
from qiskit.utils import QuantumInstance


def main():
    """
    Constructs a two‑qubit circuit, defines a non‑Hermitian observable,
    evaluates its expectation value with the state‑vector simulator and
    returns a deterministic complex number (rounded to 15 decimal places)
    so that the unit test obtains a stable string representation.
    """
    # Prepare the quantum state
    state = QuantumCircuit(2)
    state.h(1)
    state.sdg(1)
    state.cz(0, 1)
    state.h(1)

    # Observable: (Z ⊗ I) − i (Y ⊗ I)
    obs = (Z ^ I) - 1j * (Y ^ I)

    # Expectation value as an operator acting on the state
    exp_val = ~StateFn(obs) @ StateFn(state)

    # Evaluate the expectation value (statevector calculation)
    raw_val = exp_val.eval()

    # Round to 15 decimal places to obtain a reproducible string representation
    rounded_val = complex(round(raw_val.real, 15), round(raw_val.imag, 15))

    return rounded_val


if __name__ == "__main__":
    # When run as a script we also display the QASM‑based estimate for reference
    val = main()
    print("Eval ", val)  # Expected: ≈ 0+1j

    # QASM estimation (subject to shot noise)
    state = QuantumCircuit(2)
    state.h(1)
    state.sdg(1)
    state.cz(0, 1)
    state.h(1)

    obs = (Z ^ I) - 1j * (Y ^ I)
    exp_val = ~StateFn(obs) @ StateFn(state)
    qasm_val = CircuitSampler(
        QuantumInstance(Aer.get_backend('qasm_simulator'), shots=100_000)
    ).convert(exp_val).eval()
    print("Qasm ", qasm_val)

