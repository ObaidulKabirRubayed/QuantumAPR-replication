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

exp_val = (~StateFn(obs)).to_matrix() @ StateFn(state).to_statevector()

print(exp_val)

print('Eval ', exp_val[0])  # = 0+1j
print('Qasm ', CircuitSampler(QuantumInstance(Aer.get_backend('qasm_simulator'),
                               shots=100000)).convert(~StateFn(obs) @ StateFn(state)).eval())  # = 0 (up to shot noise)

