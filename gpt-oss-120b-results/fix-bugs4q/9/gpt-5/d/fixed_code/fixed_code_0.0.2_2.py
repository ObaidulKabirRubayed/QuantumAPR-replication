from qiskit.circuit import Parameter
from qiskit import pulse
from qiskit.test.mock.backends.almaden import *

phase = Parameter('phase')

# Build a schedule that includes a parametrized ShiftPhase instruction.
with pulse.build(FakeAlmaden()) as phase_test_sched:
    pulse.ShiftPhase(phase, pulse.drive_channel(0))

# Convert the instructions iterator to a list so the ShiftPhase instruction
# (including the Parameter) is visible when printed.
list(phase_test_sched.instructions)

