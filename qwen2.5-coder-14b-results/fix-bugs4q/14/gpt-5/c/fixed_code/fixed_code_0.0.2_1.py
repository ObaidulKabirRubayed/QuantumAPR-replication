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

exp_val = ~StateFn(obs) @ StateFn(state)

print(exp_val)

print('Eval ', exp_val.eval())  # = 0+1j

# Use PauliExpectation to compute the expectation value
pauli_exp = PauliExpectation().convert(exp_val)
qasm_result = CircuitSampler(QuantumInstance(Aer.get_backend('qasm_simulator'),
                                            shots=100000)).convert(pauli_exp).eval()

print('Qasm ', qasm_result)  # = 0 (up to shot noise)

