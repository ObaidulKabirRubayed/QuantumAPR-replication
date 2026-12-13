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

# For non-Hermitian observables, separate real and imaginary parts for consistent QASM evaluation
real_part = ~StateFn((Z ^ I)) @ StateFn(state)
imag_part = -1j * (~StateFn((Y ^ I)) @ StateFn(state))

print('Eval ', exp_val.eval())  # = 0+1j
print('Qasm Real ', CircuitSampler(QuantumInstance(Aer.get_backend('qasm_simulator'), shots=100000)).convert(real_part).eval())
print('Qasm Imag ', CircuitSampler(QuantumInstance(Aer.get_backend('qasm_simulator'), shots=100000)).convert(imag_part).eval())

