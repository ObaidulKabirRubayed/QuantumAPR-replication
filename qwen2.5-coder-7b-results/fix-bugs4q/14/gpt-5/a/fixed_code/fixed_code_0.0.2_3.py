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

# Compute expectation value using StateFn directly
exp_val_statevec = StateFn(obs).eval(state)

print('Eval (StateVec) ', exp_val_statevec)  # Should be 0+1j

# Compute expectation value using CircuitSampler
exp_val_qasm = CircuitSampler(QuantumInstance(Aer.get_backend('qasm_simulator'),
                               shots=100000)).convert(exp_val).eval()

print('Qasm ', exp_val_qasm)  # Should be 0 (up to shot noise)

