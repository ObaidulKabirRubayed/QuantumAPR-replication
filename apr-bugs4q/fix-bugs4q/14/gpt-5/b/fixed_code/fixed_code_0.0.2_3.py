from qiskit import Aer, QuantumCircuit

from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I, PauliExpectation
from qiskit.utils import QuantumInstance

state = QuantumCircuit(2)

state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)
print(state)

# Non-Hermitian observable, decomposable into Hermitian parts
obs = (Z ^ I) - 1j * (Y ^ I)

# Build expectation and convert to a Pauli-basis measurement for correct QASM sampling
exp_val = ~StateFn(obs) @ StateFn(state)
exp_val = PauliExpectation().convert(exp_val)

print(exp_val)

print('Eval ', exp_val.eval())  # expected ~ 0+1j
print('Qasm ', CircuitSampler(QuantumInstance(Aer.get_backend('qasm_simulator'),
                               shots=100000)).convert(exp_val).eval())  # matches eval (up to shot noise)

