from qiskit import Aer, QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I
from qiskit.utils import QuantumInstance


def main():
    # Prepare the state
    state = QuantumCircuit(2)
    state.h(1)
    state.sdg(1)
    state.cz(0, 1)
    state.h(1)

    # Observable (non-Hermitian), decomposed into Hermitian parts
    obs_z = Z ^ I
    obs_y = Y ^ I
    obs = obs_z - 1j * obs_y

    # Exact expectation value via statevector/eval
    exp_val = ~StateFn(obs) @ StateFn(state)
    exact_eval = exp_val.eval()

    # QASM-based expectation: sample Hermitian parts separately and recombine
    qi = QuantumInstance(Aer.get_backend('qasm_simulator'), shots=100000)
    sampler = CircuitSampler(qi)

    exp_z = ~StateFn(obs_z) @ StateFn(state)
    exp_y = ~StateFn(obs_y) @ StateFn(state)

    z_val = sampler.convert(exp_z).eval()
    y_val = sampler.convert(exp_y).eval()

    qasm_eval = z_val - 1j * y_val

    return exact_eval, qasm_eval

