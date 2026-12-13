import qiskit as qk
from qiskit.ignis.mitigation.measurement import complete_meas_cal

# ----------------------------------------------------------------------
# Define a quantum register that will be used for the calibration circuits.
# ----------------------------------------------------------------------
qreg = qk.QuantumRegister(7, name="q")

# Map the virtual qubits (the ones in ``qreg``) to physical qubits on the
# backend.  The keys **must** be Qubit objects that belong to the circuits
# we are going to transpile.
layout = {
    qreg[0]: 12,
    qreg[1]: 11,
    qreg[2]: 13,
    qreg[3]: 17,
    qreg[4]: 14,
    qreg[5]: 12,   # duplicate mapping is allowed for calibration circuits
    qreg[6]: 6,
}

# ----------------------------------------------------------------------
# Generate measurement‑error calibration circuits for the qubits we will
# use in the experiment (0, 1, and 2).  ``complete_meas_cal`` returns a
# list of QuantumCircuit objects and the corresponding state labels.
# ----------------------------------------------------------------------
meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2],
    qr=qreg,
    circlabel="mcal",
)

# ----------------------------------------------------------------------
# ``transpile`` expects a *circuit* (or a list of circuits) together with
# an ``initial_layout`` that refers to the **same Qubit objects** that are
# present in the circuit.  Passing the whole list directly with a layout
# that references a different Qubit instance raises the ``'not a DAG'``
# error.  We therefore transpile each circuit individually, preserving the
# layout mapping.
# ----------------------------------------------------------------------
meas_calibs = [qk.transpile(circ, initial_layout=layout) for circ in meas_calibs]

# Show one of the transpiled calibration circuits
print(meas_calibs[0])

