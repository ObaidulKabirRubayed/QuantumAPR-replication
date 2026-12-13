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

# Convert StateFn to CircuitOp to ensure compatibility with CircuitSampler
from qiskit.opflow.primitive_ops.circuit_op import CircuitOp
exp_val_circuit = CircuitOp(exp_val)

print(exp_val_circuit)

print('Eval ', exp_val.eval())  # = 0+1j
print('Qasm ', CircuitSampler(QuantumInstance(Aer.get_backend('qasm_simulator'),
                               shots=100000)).convert(exp_val_circuit).eval())  # = 0 (up to shot noise)

