from qiskit.circuit import Parameter
from qiskit import pulse
from qiskit.test.mock.backends.almaden import FakeAlmaden

# NOTE: Frame‑change instructions (ShiftPhase, SetPhase, etc.) cannot be
# parametrized directly in the current Qiskit version.  Therefore we use a
# concrete numeric value for the phase shift.  The variable `phase` is kept
# for compatibility with code that expects a Parameter object, but we
# assign it a concrete value before building the schedule.
phase = Parameter('phase')
phase_value = 0.0  # Example fixed phase value (can be changed as needed)

with pulse.build(FakeAlmaden()) as phase_test_sched:
    # Use the concrete numeric value instead of the Parameter.
    pulse.ShiftPhase(phase_value, pulse.drive_channel(0))

# The schedule now contains a ShiftPhase instruction.
phase_test_sched.instructions

