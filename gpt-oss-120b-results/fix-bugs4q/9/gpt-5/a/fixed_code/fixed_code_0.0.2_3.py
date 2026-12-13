from qiskit import pulse
from qiskit.test.mock.backends.almaden import FakeAlmaden

# Use a concrete numeric value for the phase (parameterized frame changes are not supported)
phase = 0.0

with pulse.build(FakeAlmaden()) as phase_test_sched:
    pulse.ShiftPhase(phase, pulse.drive_channel(0))

# The schedule now contains the ShiftPhase instruction
print(phase_test_sched.instructions)

