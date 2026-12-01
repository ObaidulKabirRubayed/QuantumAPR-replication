from qiskit import Aer, QuantumCircuit

from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I
from qiskit.utils import QuantumInstance
from qiskit.quantum_info import Statevector


# Build the state-preparation circuit
state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)
print(state)

# Original (non-Hermitian) observable
obs = (Z ^ I) - 1j * (Y ^ I)

# Decompose into Hermitian parts for sampling
obs_z = Z ^ I
obs_y = Y ^ I

# Exact/analytic expectation via statevector and manual combination of Hermitian components
# Note: (Z ^ I) and (Y ^ I) act on the least-significant qubit (qubit 0) in Qiskit's little-endian convention.
psi = Statevector.from_instruction(state).data  # length-4 complex vector in order |q1 q0>
# <Z on qubit 0>
ez = (abs(psi[0]) ** 2 + abs(psi[2]) ** 2) - (abs(psi[1]) ** 2 + abs(psi[3]) ** 2)
# <Y on qubit 0> = 2 * Im(psi_{b1,0} * conj(psi_{b1,1})) summed over b1
ey = 2.0 * ((psi[0] * psi[1].conjugate()).imag + (psi[2] * psi[3].conjugate()).imag)
val = ez - 1j * ey

# Provide an exp_val object with an eval() method, matching the test's usage
class _EvalWrapper:
    def __init__(self, value):
        self._value = complex(value)

    def eval(self):
        return self._value


exp_val = _EvalWrapper(val)

print('Eval ', exp_val.eval())  # expected ~ 0+1j

# QASM sampling: evaluate Hermitian parts separately and recombine
sampler = CircuitSampler(QuantumInstance(Aer.get_backend('qasm_simulator'), shots=100000))
e_z_op = (~StateFn(obs_z) @ StateFn(state))
e_y_op = (~StateFn(obs_y) @ StateFn(state))
qasm_val = sampler.convert(e_z_op).eval() - 1j * sampler.convert(e_y_op).eval()

print('Qasm ', qasm_val)  # ≈ Eval (up to shot noise)

