from qiskit import QuantumRegister, QuantumCircuit
from qiskit.converters import dag_to_circuit, circuit_to_dag
from qiskit.circuit import ControlledGate
from qiskit.dagcircuit import DAGCircuit


def main():
    qr = QuantumRegister(4, 'qr')
    ghz_circuit = QuantumCircuit(3, name='ghz')
    ghz_circuit.h(0)
    ghz_circuit.cx(0, 1)
    ghz_circuit.cx(1, 2)
    ghz = ghz_circuit.to_gate()
    cghz = ghz.control(1)
    circuit = QuantumCircuit(qr)
    circuit.append(cghz, [3, 1, 0, 2])

    ret1 = str(circuit)

    dag = circuit_to_dag(circuit)
    ret2 = None
    for node in dag.topological_op_nodes():
        if isinstance(node.op, ControlledGate):
            # Build a temporary DAG with all wires, then explicitly map them
            # to the node wires to avoid reordering during substitution.
            unctl_dag = DAGCircuit()
            for qreg in dag.qregs.values():
                unctl_dag.add_qreg(qreg)

            # Map local (unctl_dag) wires to the node's qargs order.
            wire_map = dict(zip(unctl_dag.qubits(), node.qargs))
            inv_map = {target: source for source, target in wire_map.items()}

            # Apply the base (uncontrolled) gate to the corresponding local wires
            # that will map onto the node's non-control qargs.
            base_qargs_local = [inv_map[q] for q in node.qargs[node.op.num_ctrl_qubits:]]
            unctl_dag.apply_operation_back(node.op.base_gate, base_qargs_local, node.op.params)

            ret2 = str(dag_to_circuit(unctl_dag))
            dag.substitute_node_with_dag(node, unctl_dag, wires=wire_map)

    ret3 = str(dag_to_circuit(dag))
    return ret1, ret2, ret3

