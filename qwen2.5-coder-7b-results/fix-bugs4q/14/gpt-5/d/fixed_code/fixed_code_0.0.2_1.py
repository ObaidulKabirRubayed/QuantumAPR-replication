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

exp_val = StateFn(obs) @ StateFn(state)

# Convert the statevector to a QASM representation
state_qasm = state.to_gate().to_circuit()

# Compute the expectation value using the QASM sampler
exp_val_qasm = CircuitSampler(QuantumInstance(Aer.get_backend('qasm_simulator'), shots=100000)).convert(exp_val).eval()

print(exp_val)
print(exp_val_qasm)
print('Eval ', exp_val.eval())  # = 0+1j
print('Qasm ', exp_val_qasm)  # = 0 (up to shot noise)

