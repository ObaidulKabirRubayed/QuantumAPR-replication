from qiskit.circuit import Parameter
from qiskit import pulse
from qiskit.test.mock.backends.almaden import *

phase = Parameter('phase')

with pulse.build(FakeAlmaden()) as phase_test_sched:
    phase_test_sched.add(pulse.ShiftPhase(phase, pulse.drive_channel(0)))

print(phase_test_sched.instructions)

