from qiskit import Aer, QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I, PauliExpectation
from qiskit.utils import QuantumInstance


def main():
    state = QuantumCircuit(2)

    state.h(1)
    state.sdg(1)
    state.cz(0, 1)
    state.h(1)
    print(state)

    # Non-Hermitian observable, decomposable into Hermitian parts
    obs = (Z ^ I) - 1j * (Y ^ I)

    exp_val = ~StateFn(obs) @ StateFn(state)

    print(exp_val)

    # Exact (statevector) evaluation
    print('Eval ', exp_val.eval())  # ≈ 0+1j

    # Use an Expectation converter so that sampling properly handles Pauli terms
    # and complex coefficients (imaginary parts), then sample on QASM.
    qi = QuantumInstance(
        Aer.get_backend('qasm_simulator'),
        shots=100000,
        seed_simulator=42,
        seed_transpiler=42
    )
    expectation = PauliExpectation().convert(exp_val)
    qasm_eval = CircuitSampler(qi).convert(expectation).eval()
    print('Qasm ', qasm_eval)  # ≈ 0+1j (up to shot noise)

    # Return the analytic expectation value for tests
    return exp_val.eval()


if __name__ == "__main__":
    main()

