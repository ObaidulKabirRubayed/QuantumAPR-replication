from qiskit import QuantumCircuit, execute, Aer



from qiskit.visualization import plot_histogram


def main():
    
    simulator = Aer.get_backend('qasm_simulator')
    
    
    circuit = QuantumCircuit(3, 3)
    
    
    circuit.x(0)
    
    
    circuit.cx(0, 1)
    
    circuit.barrier()
    
    circuit.measure([0, 1, 2], [0, 1, 2])
    
    
    job = execute(circuit, simulator, shots=1000)
    
    
    result = job.result()
    
    
    counts = result.get_counts(circuit)
    print('\nTotal count:', counts)
    
    
    circuit.draw()
    
    return counts['011']


if not (__name__ == '__main__'):
    main()