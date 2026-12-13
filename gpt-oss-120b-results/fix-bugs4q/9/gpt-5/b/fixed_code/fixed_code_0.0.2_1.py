from qiskit.circuit import Parameter
from qiskit import pulse
from qiskit.test.mock import FakeAlmaden

# Create a backend instance.  The mock backends do not claim to support
# parameterised frame changes, which causes the `ShiftPhase` instruction to be
# dropped when built.  We manually enable the feature so that the schedule can
# contain a parametrised `ShiftPhase`.
backend = FakeAlmaden()
backend.configuration().supports_parameterized_frame_change = True

phase = Parameter('phase')

# Build a schedule that contains a parametrised ShiftPhase instruction.
with pulse.build(backend) as phase_test_sched:
    pulse.ShiftPhase(phase, pulse.drive_channel(0))

# The schedule now holds the expected instruction.
phase_test_sched.instructions

