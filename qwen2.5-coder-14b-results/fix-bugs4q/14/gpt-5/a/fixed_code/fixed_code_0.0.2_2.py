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

print('Eval ', exp_val.eval())  # = 0+1j

# Convert the observable to a Hermitian form
hermitian_obs = (Z ^ I) + 1j * (Y ^ I)

# Recompute the expectation value with the Hermitian observable
hermitian_exp_val = ~StateFn(hermitian_obs) @ StateFn(state)

print('Hermitian Eval ', hermitian_exp_val.eval())  # Should be the conjugate of the original eval

# Convert the Hermitian observable to QASM and evaluate
print('Qasm ', CircuitSampler(QuantumInstance(Aer.get_backend('qasm_simulator'),
                               shots=100000)).convert(hermitian_exp_val).eval())  # Should match the Hermitian eval outcome

