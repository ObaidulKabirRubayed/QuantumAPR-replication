from qiskit.circuit import Parameter
from qiskit import pulse
from qiskit.test.mock.backends.almaden import *

phase = Parameter('phase')

with pulse.build(FakeAlmaden()) as phase_test_sched:
    drive_ch = pulse.drive_channel(0)
    pulse.ShiftPhase(phase, drive_ch)

sched_instructions = list(phase_test_sched.instructions)

