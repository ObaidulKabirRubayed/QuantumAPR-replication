from qiskit import Aer, QuantumCircuit

from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I
from qiskit.utils import QuantumInstance

state = QuantumCircuit(2)

state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)
print(state)

# Decompose the non-Hermitian observable into two Hermitian observables
obs1 = Z ^ I
obs2 = -1j * Y ^ I

# Calculate the expectation value for each observable separately
exp_val1 = ~StateFn(obs1) @ StateFn(state)
exp_val2 = ~StateFn(obs2) @ StateFn(state)

# Combine the results to get the final expectation value
final_exp_val = exp_val1.eval() + exp_val2.eval()

print('Eval ', final_exp_val)

# Use CircuitSampler to calculate the expectation value using QASM
qasm_exp_val = CircuitSampler(QuantumInstance(Aer.get_backend('qasm_simulator'), shots=100000)).convert(exp_val1).eval() + CircuitSampler(QuantumInstance(Aer.get_backend('qasm_simulator'), shots=100000)).convert(exp_val2).eval()

print('Qasm ', qasm_exp_val)

