from qiskit.circuit import Parameter
from qiskit import pulse
from qiskit.test.mock.backends.almaden import FakeAlmaden

# Define a symbolic parameter for the phase shift
phase = Parameter('phase')

# Build the schedule on the fake backend using a parametric instruction
with pulse.build(FakeAlmaden()) as phase_test_sched:
    # ParametricShiftPhase supports a Parameter object, while ShiftPhase does not
    pulse.ParametricShiftPhase(phase, pulse.drive_channel(0))

# The schedule now contains a ShiftPhase instruction with a symbolic parameter
phase_test_sched.instructions

