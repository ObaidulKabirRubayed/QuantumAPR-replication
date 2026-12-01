import unittest
from qiskit import QuantumRegister, QuantumCircuit
from qiskit.converters import dag_to_circuit, circuit_to_dag
from qiskit.circuit import ControlledGate
from qiskit.dagcircuit import DAGCircuit


class Test(unittest.TestCase):
    def test_f7(self):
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
                # Build a sub-DAG with the same registers
                unctl_dag = DAGCircuit()
                for qreg in dag.qregs.values():
                    unctl_dag.add_qreg(qreg)

                # Map target qubits to the sub-DAG's qubit objects
                targets = node.qargs[node.op.num_ctrl_qubits:]
                mapped_targets = []
                for t in targets:
                    mapped_t = next(qb for qb in unctl_dag.qubits
                                    if qb.register == t.register and qb.index == t.index)
                    mapped_targets.append(mapped_t)

                # Add the base gate on the target qubits (control becomes idle)
                unctl_dag.apply_operation_back(
                    node.op.base_gate, mapped_targets)

                # Explicitly map sub-DAG wires to the node's qargs to preserve wire order
                wires = {}
                for sub_q in unctl_dag.qubits:
                    dest_q = next(dq for dq in node.qargs
                                  if dq.register == sub_q.register and dq.index == sub_q.index)
                    wires[sub_q] = dest_q

                print(dag_to_circuit(unctl_dag))
                dag.substitute_node_with_dag(node, unctl_dag, wires=wires)

        print(dag_to_circuit(dag))

        self.assertEqual(str(
            circuit), '      ┌──────┐\nqr_0: ┤1     ├\n      │      │\nqr_1: ┤0 ghz ├\n      │      │\nqr_2: ┤2     ├\n      └──┬───┘\nqr_3: ───■────\n              ')
        self.assertEqual(str(dag_to_circuit(
            dag)), '      ┌──────┐\nqr_0: ┤1     ├\n      │      │\nqr_1: ┤0 ghz ├\n      │      │\nqr_2: ┤2     ├\n      └──────┘\nqr_3: ────────\n              ')
        self.assertEqual(str(dag_to_circuit(
            unctl_dag)), '              \nqr_0: ────────\n      ┌──────┐\nqr_1: ┤0     ├\n      │      │\nqr_2: ┤1 ghz ├\n      │      │\nqr_3: ┤2     ├\n      └──────┘')


if __name__ == '__main__':
    unittest.main(argv=[''])
