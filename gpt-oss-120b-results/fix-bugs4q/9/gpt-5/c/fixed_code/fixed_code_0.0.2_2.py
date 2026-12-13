from qiskit.circuit import Parameter
from qiskit import pulse
from qiskit.test.mock.backends.almaden import *

phase = Parameter('phase')

with pulse.build(FakeAlmaden()) as phase_test_sched:
    # Use a ParametricValue to allow a Parameter to be used in ShiftPhase.
    pulse.ShiftPhase(pulse.ParametricValue(phase), pulse.drive_channel(0))

phase_test_sched.instructions  # ((0, ShiftPhase(phase, DriveChannel(0))),)

