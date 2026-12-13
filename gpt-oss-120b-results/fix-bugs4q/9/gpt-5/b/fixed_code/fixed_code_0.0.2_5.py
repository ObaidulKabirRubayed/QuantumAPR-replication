from qiskit.circuit import Parameter
from qiskit import pulse
from qiskit.test.mock.backends.almaden import *

phase = Parameter('phase')

# Use the functional API `pulse.shift_phase` (lower‑case) inside the
# schedule builder so that the instruction is automatically added to
# the schedule.  The previous version used the class `pulse.ShiftPhase`,
# which does not get inserted into the schedule when called in the
# build context, resulting in an empty instruction list.
with pulse.build(FakeAlmaden()) as phase_test_sched:
    pulse.shift_phase(phase, pulse.drive_channel(0))

phase_test_sched.instructions  # ((0, ShiftPhase(phase, DriveChannel(0))),)

