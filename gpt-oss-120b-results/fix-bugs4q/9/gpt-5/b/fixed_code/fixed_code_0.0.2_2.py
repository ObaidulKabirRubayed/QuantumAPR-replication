from qiskit.circuit import Parameter
from qiskit import pulse
from qiskit.test.mock.backends.almaden import *

phase = Parameter('phase')

# Use the pulse builder helper function `shift_phase` (lower‑case) instead of the
# instruction class `ShiftPhase`.  The builder records calls to the helper
# functions, while a direct class instantiation is ignored, resulting in an
# empty schedule.
with pulse.build(FakeAlmaden()) as phase_test_sched:
    pulse.shift_phase(phase, pulse.drive_channel(0))

phase_test_sched.instructions  # ((0, ShiftPhase(phase, DriveChannel(0))),)

