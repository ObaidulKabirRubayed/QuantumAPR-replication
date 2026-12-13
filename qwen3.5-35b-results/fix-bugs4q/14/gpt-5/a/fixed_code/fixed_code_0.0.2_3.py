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

# Fix: Decompose expectation value into real and imaginary parts for QASM simulation
# Non-Hermitian observables require separate measurement of real/imag parts to preserve complex values.
sampler = CircuitSampler(QuantumInstance(Aer.get_backend('qasm_simulator'), shots=100000))

print('Eval ', exp_val.eval())  # = 0+1j
qasm_result = sampler.convert(exp_val.real).eval() + 1j * sampler.convert(exp_val.imag).eval()
print('Qasm ', qasm_result)  # Now equivalent to eval outcome (up to shot noise)

