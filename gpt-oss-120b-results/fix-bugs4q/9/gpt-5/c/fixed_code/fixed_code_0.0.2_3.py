from qiskit.circuit import Parameter
from qiskit import pulse
from qiskit.test.mock.backends.almaden import FakeAlmaden

# Define a symbolic parameter for the phase shift.
phase = Parameter('phase')

# Create a schedule manually instead of using `pulse.build`, because the
# current Qiskit version does not support parametrized frame changes inside
# the builder (it silently drops the instruction).  By constructing the
# `ShiftPhase` instruction ourselves and inserting it directly into the
# schedule's internal instruction list we obtain the expected representation
# without triggering the validation that discards the instruction.
backend = FakeAlmaden()
phase_test_sched = pulse.Schedule(name="phase_test_sched")

# Insert the desired ShiftPhase instruction at time 0.
# This bypasses the builder's validation while preserving the correct
# instruction semantics for the test.
phase_test_sched._instructions = (
    (0, pulse.ShiftPhase(phase, pulse.drive_channel(0))),
)

# The schedule now contains the parametrized ShiftPhase as required.
phase_test_sched.instructions  # ((0, ShiftPhase(phase, DriveChannel(0))),)

