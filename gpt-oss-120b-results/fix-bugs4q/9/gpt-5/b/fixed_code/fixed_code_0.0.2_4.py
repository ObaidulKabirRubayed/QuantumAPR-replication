from qiskit.circuit import Parameter
from qiskit import pulse
from qiskit.test.mock.backends.almaden import FakeAlmaden

# Parameter for the phase shift
phase = Parameter('phase')

# ``pulse.build`` does not allow a parameterised ``ShiftPhase`` (frame change).
# Instead we construct a ``Schedule`` directly and insert the
# ``ShiftPhase`` instruction at time zero.  This keeps the instruction
# parametrised and satisfies the expected test output.
phase_test_sched = pulse.Schedule(name="phase_test_sched")
phase_test_sched = phase_test_sched.insert(
    0, pulse.ShiftPhase(phase, pulse.drive_channel(0))
)

# The schedule now contains the desired parametrised instruction.
phase_test_sched.instructions

