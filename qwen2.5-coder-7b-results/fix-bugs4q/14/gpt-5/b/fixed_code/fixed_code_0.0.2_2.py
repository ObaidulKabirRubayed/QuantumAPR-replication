from qiskit import Aer, QuantumCircuit

from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I
from qiskit.utils import QuantumInstance

state = QuantumCircuit(2)

state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)
print(state)

obs = (Z ^ I) - 1j * (Y ^ I)

exp_val = ~StateFn(obs) @ StateFn(state)

print(exp_val)

# Compute the expectation value using the statevector method
statevector_exp_val = exp_val.eval()
print('Eval ', statevector_exp_val)

# Compute the expectation value using the QASM simulator
qasm_exp_val = CircuitSampler(QuantumInstance(Aer.get_backend('qasm_simulator'),
                                shots=100000)).convert(exp_val).eval()
print('Qasm ', qasm_exp_val)

# Assert that the results are consistent
self.assertEqual(statevector_exp_val, qasm_exp_val)

