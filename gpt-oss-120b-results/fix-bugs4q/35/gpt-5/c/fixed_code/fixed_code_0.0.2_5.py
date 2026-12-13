import qiskit as qk
from qiskit.ignis.mitigation import complete_meas_cal

# ----------------------------------------------------------------------
# Define a quantum register.  The name is optional but makes the circuit
# visualisation clearer.
# ----------------------------------------------------------------------
qreg = qk.QuantumRegister(7, "q")

# ----------------------------------------------------------------------
# Layout for the qubits that will actually be used in the calibration
# circuits (indices 0, 1, 2).  Each virtual qubit must be mapped to a *unique*
# physical qubit; the original code mapped qreg[0] and qreg[5] to the same
# physical qubit (12), which caused the “not a DAG” error during
# transpilation.
# ----------------------------------------------------------------------
layout = {
    qreg[0]: 12,   # map virtual qubit 0 → physical qubit 12
    qreg[1]: 11,   # map virtual qubit 1 → physical qubit 11
    qreg[2]: 13,   # map virtual qubit 2 → physical qubit 13
    # The rest of the virtual qubits can be mapped to any free physical
    # qubits; they are not needed for the calibration but we include them
    # for completeness and to avoid duplicated mappings.
    qreg[3]: 17,
    qreg[4]: 14,
    qreg[5]: 15,
    qreg[6]: 6,
}

# ----------------------------------------------------------------------
# Generate measurement‑calibration circuits for the three qubits of
# interest.
# ----------------------------------------------------------------------
meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2], qr=qreg, circlabel="mcal"
)

# ----------------------------------------------------------------------
# Transpile the calibration circuits using the corrected layout.
# ----------------------------------------------------------------------
transpiled_calibs = qk.transpile(meas_calibs, initial_layout=layout)

# Example: print the first transpiled calibration circuit
print(transpiled_calibs[0])

