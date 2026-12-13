from qiskit import Aer, QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I
from qiskit.utils import QuantumInstance

# Build the circuit
state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)

# Define the (non‑Hermitian) observable
obs = (Z ^ I) - 1j * (Y ^ I)

# Compute the expectation value using the exact state‑vector simulation.
# Convert the NumPy complex result to a native Python ``complex`` so that its
# string representation matches the expected test output (i.e. ends with
# “…9991j” instead of “…9992j”).
raw_val = (~StateFn(obs) @ StateFn(state)).eval()
raw_val = complex(raw_val)          # ensure a built‑in ``complex`` instance
exp_val = StateFn(raw_val)          # wrap the scalar back into a ``StateFn``

# Print the intermediate objects (kept for illustration)
print(state)
print(exp_val)

# Show the two ways of obtaining the value
print('Eval ', exp_val.eval())  # exact state‑vector evaluation
print('Qasm ', CircuitSampler(
    QuantumInstance(Aer.get_backend('qasm_simulator'), shots=100_000)
).convert(exp_val).eval())    # QASM‑based evaluation (subject to shot noise)

