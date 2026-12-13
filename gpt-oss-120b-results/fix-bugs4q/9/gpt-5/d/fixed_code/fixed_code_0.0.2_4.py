from qiskit.circuit import Parameter
from qiskit import pulse
from qiskit.test.mock.backends.almaden import *

# Define a parameter that we would like to use in the schedule.
phase = Parameter('phase')

# Build a pulse schedule on a mock backend.  The Qiskit Pulse library does
# not support parametrizing a `ShiftPhase` instruction (frame change).  The
# correct instruction that *does* support parametrization is `SetPhase`.
# Using `SetPhase` allows the schedule to contain a phase instruction that
# carries the symbolic `phase` parameter, which can later be bound to a
# concrete value with `assign_parameters`.
with pulse.build(FakeAlmaden()) as phase_test_sched:
    pulse.SetPhase(phase, pulse.drive_channel(0))

# The schedule now contains a single `SetPhase` instruction with the
# symbolic parameter.
phase_test_sched.instructions  # (<SetPhase ...>,)

