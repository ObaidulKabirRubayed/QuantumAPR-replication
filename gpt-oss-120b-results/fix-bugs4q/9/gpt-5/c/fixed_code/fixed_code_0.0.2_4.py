from qiskit.circuit import Parameter
from qiskit import pulse
from qiskit.test.mock import FakeAlmaden

# Define a symbolic phase parameter.
phase = Parameter('phase')

# Directly create a ScheduleBlock and add the parametric ShiftPhase instruction.
# Using ``pulse.build`` with a mock backend discards the instruction because
# frame‑change parametrization is not supported for that backend.
phase_test_sched = pulse.ScheduleBlock(name="phase_test_sched")
phase_test_sched += pulse.ShiftPhase(phase, pulse.DriveChannel(0))

# The instructions now contain the expected ShiftPhase instruction.
# (In a test environment the tuple can be accessed directly:
#   phase_test_sched.instructions)

