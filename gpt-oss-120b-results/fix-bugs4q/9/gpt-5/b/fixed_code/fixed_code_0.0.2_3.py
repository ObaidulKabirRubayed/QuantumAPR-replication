from qiskit.circuit import Parameter
from qiskit import pulse
from qiskit.test.mock.backends.almaden import *

phase = Parameter('phase')

# Use the schedule builder's `shift_phase` method to add a parametrized
# ShiftPhase instruction to the schedule. Directly calling the
# `ShiftPhase` instruction does not register it inside the builder,
# resulting in an empty instruction list.
with pulse.build(FakeAlmaden()) as phase_test_sched:
    phase_test_sched.shift_phase(phase, pulse.drive_channel(0))

phase_test_sched.instructions  # ((0, ShiftPhase(phase, DriveChannel(0))),)

