from qiskit.circuit import Parameter
from qiskit import pulse
from qiskit.test.mock.backends.almaden import *

phase = Parameter('phase')

with pulse.build(FakeAlmaden()) as phase_test_sched:
    pulse.set_frequency(1.0e9, pulse.drive_channel(0))  # Set a frequency to enable frame change
    pulse.ShiftPhase(phase, pulse.drive_channel(0))

phase_test_sched.instructions  # Should now include the ShiftPhase instruction

