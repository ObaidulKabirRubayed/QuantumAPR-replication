from qiskit import Aer, QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I, PauliExpectation
from qiskit.utils import QuantumInstance

# State preparation
state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)
print(state)

# Non-Hermitian observable that can be decomposed into two Hermitian parts
obs = (Z ^ I) - 1j * (Y ^ I)

# Exact (statevector) expectation value
exact_val = (~StateFn(obs) @ StateFn(state)).eval()
print(exact_val)
print('Eval ', exact_val)  # expected: ~0+1j

# QASM sampling: evaluate Hermitian components separately and recombine
qi = QuantumInstance(Aer.get_backend('qasm_simulator'), shots=100000)
sampler = CircuitSampler(qi)

# Measure <Z ⊗ I>
ez_expr = PauliExpectation().convert(~StateFn(Z ^ I) @ StateFn(state))
ez = sampler.convert(ez_expr).eval()

# Measure <Y ⊗ I>
ey_expr = PauliExpectation().convert(~StateFn(Y ^ I) @ StateFn(state))
ey = sampler.convert(ey_expr).eval()

# Recombine with the complex coefficient
qasm_val = ez - 1j * ey
print('Qasm ', qasm_val)  # should match eval (up to shot noise)

