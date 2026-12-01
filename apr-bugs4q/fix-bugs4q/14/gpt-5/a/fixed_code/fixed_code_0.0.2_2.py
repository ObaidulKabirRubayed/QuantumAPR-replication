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

# Build expectation operator
exp_val = StateFn(obs, is_measurement=True) @ StateFn(state)
print(exp_val)

# Statevector evaluation (analytic)
print('Eval ', exp_val.eval())  # = 0+1j

# QASM sampling evaluation: convert to Pauli-basis measurements first
qi = QuantumInstance(Aer.get_backend('qasm_simulator'), shots=100000)
expectation = PauliExpectation().convert(exp_val)
print('Qasm ', CircuitSampler(qi).convert(expectation).eval())  # ≈ 0+1j (up to shot noise)

