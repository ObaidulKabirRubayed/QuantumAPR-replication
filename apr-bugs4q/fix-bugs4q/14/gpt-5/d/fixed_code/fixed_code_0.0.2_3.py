from qiskit import Aer, QuantumCircuit

from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I, PauliExpectation
from qiskit.utils import QuantumInstance


def main():
    state = QuantumCircuit(2)
    state.h(1)
    state.sdg(1)
    state.cz(0, 1)
    state.h(1)

    obs = (Z ^ I) - 1j * (Y ^ I)

    exp_val = ~StateFn(obs) @ StateFn(state)

    # Analytic evaluation
    exp_val_eval = exp_val.eval()

    # Convert to a measurable form (basis changes for Pauli terms) before sampling
    measurable = PauliExpectation().convert(exp_val)
    qasm_sampler = CircuitSampler(
        QuantumInstance(Aer.get_backend('qasm_simulator'), shots=100000)
    )
    qasm_val = qasm_sampler.convert(measurable).eval()

    return exp_val_eval, qasm_val


if __name__ == "__main__":
    eval_val, qasm_val = main()
    print("Eval ", eval_val)  # = 0+1j
    print("Qasm ", qasm_val)  # ≈ 0+1j (up to shot noise)

