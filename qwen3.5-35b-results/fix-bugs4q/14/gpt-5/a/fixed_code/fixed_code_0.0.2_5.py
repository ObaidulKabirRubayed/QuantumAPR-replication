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

# Fix: Non-Hermitian observables must be decomposed into real and imaginary Hermitian parts for QASM sampling
obs_real = Z ^ I
obs_imag = -Y ^ I
exp_val_real = ~StateFn(obs_real) @ StateFn(state)
exp_val_imag = ~StateFn(obs_imag) @ StateFn(state)

quantum_instance = QuantumInstance(Aer.get_backend('qasm_simulator'), shots=100000)
sampler = CircuitSampler(quantum_instance)
print('Qasm ', sampler.convert(exp_val_real).eval() + 1j * sampler.convert(exp_val_imag).eval())  # = 0+1j (up to shot noise)

