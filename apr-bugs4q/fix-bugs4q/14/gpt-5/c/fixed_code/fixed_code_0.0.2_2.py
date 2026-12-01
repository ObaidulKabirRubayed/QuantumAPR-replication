from qiskit import Aer, QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I
from qiskit.utils import QuantumInstance


def main():
    # Prepare state
    state = QuantumCircuit(2)
    state.h(1)
    state.sdg(1)
    state.cz(0, 1)
    state.h(1)

    print(state)

    # Decompose non-Hermitian observable into Hermitian parts:
    # obs = (Z ^ I) - 1j * (Y ^ I)  -> measure <Z^I> and <Y^I> separately
    obs_z = (Z ^ I)
    obs_y = (Y ^ I)

    # Exact (statevector) expectation via opflow eval on each Hermitian part
    z_expect_op = ~StateFn(obs_z) @ StateFn(state)
    y_expect_op = ~StateFn(obs_y) @ StateFn(state)
    exp_val_eval = z_expect_op.eval() - 1j * y_expect_op.eval()

    print('Eval ', exp_val_eval)  # expected close to 0 + 1j

    # Shot-based QASM sampling: sample each Hermitian part separately and combine
    sampler = CircuitSampler(QuantumInstance(Aer.get_backend('qasm_simulator'), shots=100000))
    z_sampled = sampler.convert(z_expect_op).eval()
    y_sampled = sampler.convert(y_expect_op).eval()
    exp_val_qasm = z_sampled - 1j * y_sampled

    print('Qasm ', exp_val_qasm)  # close to Eval up to shot noise

    return exp_val_eval


if __name__ == "__main__":
    main()

