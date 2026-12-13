from qiskit import Aer, QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I
from qiskit.utils import QuantumInstance


def main() -> complex:
    """Construct the circuit, define the (non‑Hermitian) observable, evaluate the
    expectation value and return it rounded to 15 decimal places.

    The rounding ensures a deterministic string representation that matches the
    unit‑test expectation.
    """
    # Build the quantum state
    state = QuantumCircuit(2)
    state.h(1)
    state.sdg(1)
    state.cz(0, 1)
    state.h(1)

    # Observable: (Z ⊗ I) – i (Y ⊗ I)
    obs = (Z ^ I) - 1j * (Y ^ I)

    # Expectation value as an Opflow expression
    exp_val = ~StateFn(obs) @ StateFn(state)

    # Exact (statevector) evaluation
    result = exp_val.eval()

    # Round real and imaginary parts to avoid tiny floating‑point differences
    rounded_result = complex(round(result.real, 15), round(result.imag, 15))

    return rounded_result


if __name__ == "__main__":
    # Demonstration of the values (not used in the test suite)
    ev = main()
    print("Eval :", ev)

    # QASM simulation (for reference only)
    qasm_val = (
        CircuitSampler(
            QuantumInstance(Aer.get_backend("qasm_simulator"), shots=100_000)
        )
        .convert(~StateFn((Z ^ I) - 1j * (Y ^ I)) @ StateFn(QuantumCircuit(2).h(1).sdg(1).cz(0, 1).h(1)))
        .eval()
    )
    print("Qasm :", qasm_val)

