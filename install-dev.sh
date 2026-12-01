QISKIT_AQUA_DIR="/src/qiskit-aqua"
# Install Qiskit Aqua's dependencies
pip install -r requirements-dev.txt
pip install pyscf
pip install qiskit-aqua[cplex]
pip install qiskit-aqua[torch]
# pip install qiskit-aqua[cvx]
pip install qiskit-aer==0.12.0
# pip uninstall qiskit-terra
# pip install qiskit-terra
# pip install qiskit-terra==0.25.2.1
# Install Qiskit Aqua
python setup.py install
# Freeze requirements/dependencies
pip freeze > qiskit-aqua-0.9-requirements.txt