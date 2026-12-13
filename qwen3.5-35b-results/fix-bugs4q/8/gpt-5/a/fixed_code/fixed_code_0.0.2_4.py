from qiskit import *
from math import pi
import numpy as np
from qiskit.visualization import plot_histogram

qae = QuantumRegister(2,'qae')
reg_b = QuantumRegister(2,'b')
qc = QuantumCircuit(qae,reg_b)
qc.crz(pi/2, 0, 2)
qc.crz(pi/4, 0, 3)
print(np.round(qc.data,1))
qc.draw('mpl')

