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

# Use a measurement StateFn for possibly non-Hermitian observables
exp_val = StateFn(obs, is_measurement=True) @ StateFn(state)

print(exp_val)

print('Eval ', exp_val.eval())  # should be complex

# Decompose into measurable Pauli terms before sampling on a QASM backend
backend = Aer.get_backend('qasm_simulator')
qi = QuantumInstance(backend, shots=100000)
sampler = CircuitSampler(qi)
exp_val_meas = PauliExpectation().convert(exp_val)

print('Qasm ', sampler.convert(exp_val_meas).eval())  # matches eval (up to shot noise)

