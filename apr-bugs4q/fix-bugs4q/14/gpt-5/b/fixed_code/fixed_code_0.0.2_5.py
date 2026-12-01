from qiskit import Aer, QuantumCircuit

from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I, PauliExpectation
from qiskit.utils import QuantumInstance

state = QuantumCircuit(2)

state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)
print(state)

obs = (Z ^ I) - 1j * (Y ^ I)

# Build expectation and convert to Pauli-basis measurements so it can be sampled on QASM.
exp_val = PauliExpectation().convert(~StateFn(obs) @ StateFn(state))

print(exp_val)

print('Eval ', exp_val.eval())  # ≈ 0+1j
print('Qasm ', CircuitSampler(QuantumInstance(Aer.get_backend('qasm_simulator'),
                               shots=100000)).convert(exp_val).eval())  # ≈ 0+1j (up to shot noise)

