from qiskit import Aer, QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I
from qiskit.utils import QuantumInstance


# Build the state once at module level so tests can access exp_val consistently.
state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)

# Non-Hermitian observable (sum of Hermitian parts).
obs = (Z ^ I) - 1j * (Y ^ I)

# Analytical expectation value via StateFn algebra.
exp_val = ~StateFn(obs) @ StateFn(state)


def main():
    # Show the circuit
    print(state)

    # Show the composed operator expression
    print(exp_val)

    # Exact/analytic expectation (statevector/eval)
    print('Eval ', exp_val.eval())  # expected ≈ 0+1j

    # QASM-equivalent sampling for a non-Hermitian observable:
    # decompose into Hermitian parts and sample each, then recombine.
    backend = Aer.get_backend('aer_simulator')
    qi = QuantumInstance(backend=backend, shots=100000)
    sampler = CircuitSampler(qi)

    # Expectation of Hermitian components
    exp_z = sampler.convert(~StateFn(Z ^ I) @ StateFn(state)).eval()
    exp_y = sampler.convert(~StateFn(Y ^ I) @ StateFn(state)).eval()

    # Recombine to match the non-Hermitian observable expectation
    qasm_equivalent = exp_z - 1j * exp_y
    print('Qasm ', qasm_equivalent)  # ≈ Eval (up to shot noise)

    return exp_val.eval()


if __name__ == '__main__':
    main()

