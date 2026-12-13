from qiskit.circuit import Parameter
from qiskit import pulse
from qiskit.test.mock.backends.almaden import *

phase = Parameter('phase')

def apply_phase(sched, phase_value):
    sched += pulse.ShiftPhase(phase_value, pulse.drive_channel(0))

with pulse.build(FakeAlmaden()) as phase_test_sched:
    apply_phase(phase_test_sched, phase)

phase_test_sched.instructions # ((0, ShiftPhase(phase, DriveChannel(0))),)

