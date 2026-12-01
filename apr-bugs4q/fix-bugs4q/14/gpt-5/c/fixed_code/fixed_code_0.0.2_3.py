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
    print(state)

    # Non-Hermitian observable can be decomposed into Hermitian parts
    # obs = (Z ^ I) - 1j * (Y ^ I)
    obs_re = (Z ^ I)
    obs_im = (Y ^ I)

    # Build the opflow expression for the full observable
    global exp_val
    exp_val = ~StateFn(obs_re - 1j * obs_im) @ StateFn(state)

    print(exp_val)
    print('Eval ', exp_val.eval())  # expected ~ 0+1j

    # QASM sampling path: sample Hermitian parts separately and recombine
    qi = QuantumInstance(
        Aer.get_backend('qasm_simulator'),
        shots=100000,
        seed_simulator=123,
        seed_transpiler=123,
    )
    sampler = CircuitSampler(qi)

    # Real part: <Z ⊗ I>, Imag part: <Y ⊗ I>, then combine as <Z> - i<Y>
    exp_re = ~StateFn(obs_re) @ StateFn(state)
    exp_im = ~StateFn(obs_im) @ StateFn(state)

    re_val = sampler.convert(exp_re).eval()
    im_val = sampler.convert(exp_im).eval()

    qasm_val = re_val - 1j * im_val
    print('Qasm ', qasm_val)  # should match the eval result (up to shot noise)
    return exp_val.eval()


# Execute when run as a script
if __name__ == "__main__":
    main()

