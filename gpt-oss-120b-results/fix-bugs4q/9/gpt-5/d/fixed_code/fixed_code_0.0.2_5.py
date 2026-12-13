from qiskit.circuit import Parameter
from qiskit import pulse
from qiskit.test.mock.backends.almaden import *

# Define a parameter that we want to use for the phase shift.
phase = Parameter('phase')

# `ShiftPhase` (a frame‑change instruction) does not support parametrization.
# Use `SetPhase`, which *does* accept a ParameterExpression, to achieve the
# same effect while keeping the schedule printable.
with pulse.build(FakeAlmaden()) as phase_test_sched:
    pulse.SetPhase(phase, pulse.drive_channel(0))

# The schedule now contains a single `SetPhase` instruction parameterized by `phase`.
phase_test_sched.instructions  # (SetPhase(...),)

