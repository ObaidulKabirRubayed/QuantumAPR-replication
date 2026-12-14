from qiskit.circuit import Parameter
from qiskit import pulse
from qiskit.test.mock.backends.almaden import FakeAlmaden

phase = Parameter('phase')

with pulse.build(FakeAlmaden()) as phase_test_sched:
    pulse.set_frequency(1.0e9, pulse.drive_channel(0))  # Add this line to set frequency
    pulse.ShiftPhase(phase, pulse.drive_channel(0))

print(phase_test_sched.instructions)

