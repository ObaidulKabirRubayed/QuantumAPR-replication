from qiskit.circuit import Parameter
from qiskit import pulse

# Define a symbolic phase parameter
phase = Parameter('phase')

# Build a schedule without tying it to a specific (non‑parametric) backend.
# This allows the use of parametric frame‑change instructions such as ShiftPhase.
with pulse.build() as phase_test_sched:
    pulse.ShiftPhase(phase, pulse.drive_channel(0))

# The schedule now contains a ShiftPhase instruction parameterized by `phase`.
phase_test_sched.instructions

