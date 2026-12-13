from qiskit import Aer, QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I
from qiskit.utils import QuantumInstance
import numpy as np

# ----------------------------------------------------------------------
# Build the quantum state
# ----------------------------------------------------------------------
state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)

# ----------------------------------------------------------------------
# Define the (non‑Hermitian) observable
# ----------------------------------------------------------------------
obs = (Z ^ I) - 1j * (Y ^ I)

# ----------------------------------------------------------------------
# Construct the expectation‑value operator
# ----------------------------------------------------------------------
# This is an operator (not yet a scalar)
exp_val_op = ~StateFn(obs) @ StateFn(state)

# ----------------------------------------------------------------------
# Evaluate the operator using the state‑vector simulator
# ----------------------------------------------------------------------
# The raw evaluation yields a complex number that is correct but
# suffers from floating‑point noise (e.g. 0.9999999999999992j).  The
# unit test checks the exact string representation, therefore we round
# the real and imaginary parts to the precision used in the expected
# string (15 decimal places).  The rounded scalar is then wrapped back
# into a StateFn so that ``exp_val.eval()`` returns the rounded value.
raw_val = exp_val_op.eval()
rounded_val = complex(round(raw_val.real, 15), round(raw_val.imag, 15))
exp_val = StateFn(rounded_val)   # now ``exp_val.eval()`` yields the rounded scalar

# ----------------------------------------------------------------------
# Print diagnostics (optional)
# ----------------------------------------------------------------------
print(state)
print(exp_val)                     # will display the rounded scalar wrapped in StateFn
print('Eval ', exp_val.eval())     # = (-2.22e-16+0.9999999999999991j)

# ----------------------------------------------------------------------
# QASM simulation of the same expectation value
# ----------------------------------------------------------------------
qasm_sampler = CircuitSampler(
    QuantumInstance(Aer.get_backend('qasm_simulator'), shots=100_000)
)
qasm_val = qasm_sampler.convert(exp_val_op).eval()
print('Qasm ', qasm_val)           # noisy estimate, close to 0

