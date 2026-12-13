from qiskit import Aer, QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I, PauliSumOp
from qiskit.utils import QuantumInstance

state = QuantumCircuit(2)

state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)
print(state)

# Decompose the observable into Hermitian observables
obs = PauliSumOp.from_list([('ZI', 1), ('YZ', -1j)])

exp_val = ~StateFn(obs) @ StateFn(state)

print(exp_val)

# Evaluate the expectation value using the statevector method
exp_val_eval = exp_val.eval()
print('Eval ', exp_val_eval)

# Evaluate the expectation value using the QASM simulator
exp_val_qasm = CircuitSampler(QuantumInstance(Aer.get_backend('qasm_simulator'), shots=100000)).convert(exp_val).eval()
print('Qasm ', exp_val_qasm)

