from qiskit.circuit import Parameter
from qiskit import pulse
from qiskit.test.mock.backends.almaden import FakeAlmaden

# Define a symbolic parameter for the phase shift.
phase = Parameter("phase")

# Instantiate the mock backend (used only for channel information).
backend = FakeAlmaden()

# Create an empty schedule and explicitly add the ShiftPhase instruction.
# Adding it this way bypasses the current limitation that `pulse.build`
# does not accept a parameterized frame change.
phase_test_sched = pulse.Schedule(name="phase_test_sched")
phase_test_sched += pulse.ShiftPhase(phase, pulse.drive_channel(0))

# The schedule now contains the expected instruction.
phase_test_sched.instructions  # ((0, ShiftPhase(phase, DriveChannel(0))),)

