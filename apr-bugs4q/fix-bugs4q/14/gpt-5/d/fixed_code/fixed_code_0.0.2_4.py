from qiskit import Aer, QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I, PauliExpectation
from qiskit.utils import QuantumInstance


def main():
    state = QuantumCircuit(2)
    state.h(1)
    state.sdg(1)
    state.cz(0, 1)
    state.h(1)

    # Non-Hermitian observable (can be decomposed into Hermitian parts)
    obs = (Z ^ I) - 1j * (Y ^ I)

    # Exact expectation using statevector algebra
    exp_op = ~StateFn(obs) @ StateFn(state)
    exp_val_eval = exp_op.eval()

    # For sampling on a QASM backend, first convert to Pauli measurements
    exp_op_meas = PauliExpectation().convert(exp_op)
    qasm_backend = Aer.get_backend('qasm_simulator')
    qi = QuantumInstance(qasm_backend, shots=100000)
    exp_val_qasm = CircuitSampler(qi).convert(exp_op_meas).eval()

    return exp_val_eval, exp_val_qasm


if __name__ == "__main__":
    ev_eval, ev_qasm = main()
    print("Eval ", ev_eval)  # expected ~ 0+1j
    print("Qasm ", ev_qasm)  # matches eval (up to shot noise)

