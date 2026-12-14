from qiskit.circuit import Parameter
from qiskit import pulse
from qiskit.test.mock.backends.almaden import *

phase = Parameter('phase')

with pulse.build(FakeAlmaden()) as phase_test_sched:
    pulse.ShiftPhase(1.0, pulse.drive_channel(0))  # Use a specific value for demonstration

phase_test_sched.instructions

