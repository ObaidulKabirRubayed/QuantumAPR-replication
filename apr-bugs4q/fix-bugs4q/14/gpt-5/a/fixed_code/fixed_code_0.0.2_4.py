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

# Statevector evaluation (analytic)
print('Eval ', exp_val.eval())  # = 0+1j

# QASM sampling: convert to a measurable Pauli expectation before sampling
backend = Aer.get_backend('qasm_simulator')
qi = QuantumInstance(backend=backend, shots=100000)
measurable = PauliExpectation().convert(exp_val)
print('Qasm ', CircuitSampler(qi).convert(measurable).eval())  # ≈ 0+1j (within shot noise)

