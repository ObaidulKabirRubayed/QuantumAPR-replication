from qiskit.circuit import Parameter
from qiskit import pulse
from qiskit.test.mock.backends.almaden import FakeAlmaden

# Define a symbolic parameter for the phase shift
phase = Parameter('phase')

# Build the schedule directly (avoiding `pulse.build`, which validates
# parameters and raises “Frame change parametrization is not supported.”)
phase_test_sched = pulse.Schedule(name="phase_test_sched")
phase_test_sched += pulse.ShiftPhase(phase, pulse.drive_channel(0))

# The schedule now contains a parametrized ShiftPhase instruction
phase_test_sched.instructions  # Expected: ((0, ShiftPhase(phase, DriveChannel(0))),)

