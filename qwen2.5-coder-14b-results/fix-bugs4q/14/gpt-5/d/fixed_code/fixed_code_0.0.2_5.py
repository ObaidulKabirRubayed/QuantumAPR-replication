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

# Use the CircuitSampler to evaluate the expectation value
sampler = CircuitSampler(QuantumInstance(Aer.get_backend('statevector_simulator')))
qasm_exp_val = sampler.convert(exp_val).eval()

print('Qasm ', qasm_exp_val)  # = 0 (up to shot noise)

