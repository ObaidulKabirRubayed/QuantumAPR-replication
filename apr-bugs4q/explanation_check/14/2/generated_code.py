from qiskit import Aer, QuantumCircuit

from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I, PauliExpectation
from qiskit.utils import QuantumInstance

# Prepare the 2-qubit circuit
state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)
print(state)

# Non-Hermitian observable which decomposes into Hermitian parts
obs = (Z ^ I) - 1j * (Y ^ I)

# Build the expectation as a measurement composed with the state
# (avoids an adjoint + matmul path and expresses the intent explicitly)
exp_val = StateFn(obs, is_measurement=True).compose(StateFn(state))

print(exp_val)

# Statevector (analytic) evaluation
print('Eval ', exp_val.eval())  # ~ 0 + 1j

# QASM sampling: convert to a sum of measurable Pauli expectations first
qi = QuantumInstance(Aer.get_backend('qasm_simulator'), shots=100000)
sampler = CircuitSampler(qi)
measurable = PauliExpectation().convert(exp_val)
print('Qasm ', sampler.convert(measurable).eval())  # ~ 0 + 1j (up to shot noise)

