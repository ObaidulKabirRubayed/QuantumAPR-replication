from qiskit.circuit import Parameter
from qiskit import pulse
from qiskit.test.mock.backends.almaden import *

phase = Parameter('phase')

with pulse.build(FakeAlmaden()) as phase_test_sched:
    # Use the builder API to append the instruction to the schedule
    pulse.shift_phase(phase, pulse.drive_channel(0))

phase_test_sched.instructions  # Expected: ((0, ShiftPhase(phase, DriveChannel(0))),)

