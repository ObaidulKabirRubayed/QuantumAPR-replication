from qiskit.circuit import Parameter
from qiskit import pulse
from qiskit.test.mock.backends.almaden import *

phase = Parameter('phase')

with pulse.build(FakeAlmaden()) as phase_test_sched:
    # Use the builder primitive to record the instruction in the schedule
    pulse.shift_phase(phase, pulse.drive_channel(0))

phase_test_sched.instructions

