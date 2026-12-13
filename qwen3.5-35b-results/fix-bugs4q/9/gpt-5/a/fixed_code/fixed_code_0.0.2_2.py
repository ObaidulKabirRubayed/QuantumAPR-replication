from qiskit.circuit import Parameter
from qiskit import pulse
from qiskit.test.mock.backends.almaden import *

phase = Parameter('phase')

sched = pulse.Schedule(name="shift_sched")
sched += pulse.ShiftPhase(phase, pulse.drive_channel(0))

phase_test_sched = sched

