from qiskit import pulse
from qiskit.test.mock.backends.almaden import FakeAlmaden

# Parametric frame changes (e.g., ShiftPhase with a Parameter) are not supported.
# Use a concrete numeric value for the phase instead.
phase_value = 0.0  # radians

with pulse.build(FakeAlmaden()) as phase_test_sched:
    pulse.ShiftPhase(phase_value, pulse.drive_channel(0))

# The schedule now contains a ShiftPhase instruction.
phase_test_sched.instructions

