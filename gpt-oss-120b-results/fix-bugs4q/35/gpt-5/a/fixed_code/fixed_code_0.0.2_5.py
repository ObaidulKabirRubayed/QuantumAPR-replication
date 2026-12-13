import qiskit as qk
from qiskit.ignis.mitigation.measurement import complete_meas_cal

# ----------------------------------------------------------------------
# Define a quantum register that will be shared by the calibration circuits
# ----------------------------------------------------------------------
qreg = qk.QuantumRegister(7, name="q")

# ----------------------------------------------------------------------
# Provide a *valid* initial layout.
# The keys must be the virtual qubits (from ``qreg``) and the values must be
# distinct physical‑qubit indices on the backend.  The original code mapped
# two virtual qubits to the same physical qubit (12), which caused the
# ``DAGCircuitError: 'not a DAG'`` during transpilation.
# ----------------------------------------------------------------------
layout = {
    qreg[0]: 12,
    qreg[1]: 11,
    qreg[2]: 13,
    qreg[3]: 17,
    qreg[4]: 14,
    qreg[5]: 15,   # changed from 12 → 15 to avoid duplicate mapping
    qreg[6]: 6,
}

# --------------------------------------------------------------
# Create measurement‑calibration circuits for the logical qubits
# 0, 1 and 2.  ``complete_meas_cal`` returns a list of circuits and
# the list of corresponding state labels.
# --------------------------------------------------------------
meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2],
    qr=qreg,
    circlabel="mcal",
)
print(meas_calibs[0])

# --------------------------------------------------------------
# Transpile the calibration circuits using the specified layout.
# Use the top‑level ``qk.transpile`` (the modern API) instead of the
# deprecated ``qk.compiler.transpile``.
# --------------------------------------------------------------
transpiled_calibs = qk.transpile(meas_calibs, initial_layout=layout)

# The resulting ``transpiled_calibs`` can now be executed on a backend
# that has the corresponding physical qubits.

