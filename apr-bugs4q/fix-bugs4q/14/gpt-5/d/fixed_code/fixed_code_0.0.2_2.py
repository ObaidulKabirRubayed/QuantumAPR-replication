from qiskit import Aer, QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I, PauliExpectation
from qiskit.utils import QuantumInstance


def main():
    # Prepare the 2-qubit state
    state = QuantumCircuit(2)
    state.h(1)
    state.sdg(1)
    state.cz(0, 1)
    state.h(1)

    # Non-Hermitian observable (can be decomposed into Hermitian parts)
    # O = (Z ^ I) - 1j * (Y ^ I)
    z_op = (Z ^ I)
    y_op = (Y ^ I)

    # Exact expectation via statevector
    obs = z_op - 1j * y_op
    exp_val = ~StateFn(obs) @ StateFn(state)
    exp_val_eval = complex(exp_val.eval())

    # Shot-based evaluation on QASM by sampling each Hermitian component separately
    qi = QuantumInstance(Aer.get_backend('qasm_simulator'), shots=100000)
    sampler = CircuitSampler(qi)

    # Convert each Hermitian term to a measurement circuit
    expectation = PauliExpectation()
    meas_z = expectation.convert(~StateFn(z_op) @ StateFn(state))
    meas_y = expectation.convert(~StateFn(y_op) @ StateFn(state))

    # Sample and recombine with complex coefficients
    val_z = sampler.convert(meas_z).eval()
    val_y = sampler.convert(meas_y).eval()
    qasm_val = complex(val_z) - 1j * complex(val_y)

    return exp_val_eval, qasm_val


if __name__ == "__main__":
    eval_val, qasm_val = main()
    print("Eval  ", eval_val)
    print("QASM  ", qasm_val)

