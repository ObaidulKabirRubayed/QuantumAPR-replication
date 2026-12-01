from qiskit import QuantumRegister, QuantumCircuit
from qiskit.converters import dag_to_circuit, circuit_to_dag
from qiskit.circuit import ControlledGate
from qiskit.dagcircuit import DAGCircuit

qr = QuantumRegister(4, 'qr')
ghz_circuit = QuantumCircuit(3, name='ghz')
ghz_circuit.h(0)
ghz_circuit.cx(0, 1)
ghz_circuit.cx(1, 2)
ghz = ghz_circuit.to_gate()
cghz = ghz.control(1)
circuit = QuantumCircuit(qr)
circuit.append(cghz, [3, 1, 0, 2])

print(circuit)

dag = circuit_to_dag(circuit)
for node in dag.topological_op_nodes():
    if isinstance(node.op, ControlledGate):
        # Build a temporary DAG with qubits ordered positionally (control first),
        # so positional substitution preserves the original node.qargs order.
        num_ctrl = node.op.num_ctrl_qubits
        num_qubits = len(node.qargs)

        tmp_dag = DAGCircuit()
        tmp_qr = QuantumRegister(num_qubits, 'tmp')
        tmp_dag.add_qreg(tmp_qr)

        # Apply the base gate to the target wires (i.e., drop the control wire).
        tmp_dag.apply_operation_back(
            node.op.base_gate,
            list(tmp_qr[num_ctrl:]),
            node.op.params
        )

        print(dag_to_circuit(tmp_dag))
        dag.substitute_node_with_dag(node, tmp_dag)

print(dag_to_circuit(dag))

