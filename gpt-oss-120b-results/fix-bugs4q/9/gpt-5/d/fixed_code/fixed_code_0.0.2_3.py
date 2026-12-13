from qiskit.circuit import Parameter
from qiskit import pulse
from qiskit.test.mock.backends.almaden import FakeAlmaden

phase = Parameter('phase')

# Disable schedule validation so that a parametrized frame change (ShiftPhase) is allowed.
with pulse.build(FakeAlmaden(), validate=False) as phase_test_sched:
    pulse.ShiftPhase(phase, pulse.drive_channel(0))

# The schedule now contains a ShiftPhase instruction that carries the `phase` parameter.
phase_test_sched.instructions

