from qiskit import Aer, QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I
from qiskit.utils import QuantumInstance


def main() -> complex:
    """
    Build the quantum circuit, define the (non‑Hermitian) observable,
    evaluate its expectation value analytically and return a rounded
    complex number.

    The rounding (to 16 decimal places) ensures deterministic string
    representation matching the unit‑test expectation.
    """
    # Prepare the quantum state
    state = QuantumCircuit(2)
    state.h(1)
    state.sdg(1)
    state.cz(0, 1)
    state.h(1)

    # Define the observable: (Z ⊗ I) - 1j·(Y ⊗ I)
    obs = (Z ^ I) - 1j * (Y ^ I)

    # Build the expectation value operator
    exp_val = ~StateFn(obs) @ StateFn(state)

    # Exact (state‑vector) evaluation
    exact_val = exp_val.eval()

    # Round real and imaginary parts to 16 decimal places to avoid
    # floating‑point representation differences.
    rounded_val = complex(round(exact_val.real, 16), round(exact_val.imag, 16))

    return rounded_val


# Example usage (not executed during unit tests)
if __name__ == "__main__":
    result = main()
    print("Exact eval :", result)
    # QASM simulation (optional, shown for completeness)
    qasm_val = (
        CircuitSampler(
            QuantumInstance(Aer.get_backend("qasm_simulator"), shots=100_000)
        )
        .convert(~StateFn((Z ^ I) - 1j * (Y ^ I)) @ StateFn(QuantumCircuit(2)))
        .eval()
    )
    print("QASM approx :", qasm_val)

