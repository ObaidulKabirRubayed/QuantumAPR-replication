from qiskit.circuit import Parameter
from qiskit import pulse

# Define a symbolic phase parameter.
phase = Parameter('phase')

# Create a parametric ShiftPhase instruction directly.
# This does **not** attempt to build a schedule (which would require a concrete value),
# so the instruction can retain the Parameter object.
shift_instr = pulse.ShiftPhase(phase, pulse.drive_channel(0))

# The resulting object is a ShiftPhase instruction whose ``phase`` attribute is the
# Parameter defined above.
shift_instr

