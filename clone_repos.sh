# Qiskit-Aqua
# ================
QISKIT_AQUA_DIR="/src/qiskit-aqua"
# Remove any previous file and directory
rm -rf "$QISKIT_AQUA_DIR"
git clone https://github.com/Qiskit/qiskit-aqua.git "$QISKIT_AQUA_DIR"
cd "$QISKIT_AQUA_DIR"
# Switch to 'stable/0.9' branch
git checkout stable/0.9
# Switch to lastest commit
# git checkout 59d2fa05983e4279ff0ce9e344e9a071e661c7e6 # -> 0.9.2
git checkout 08ea5a474cc7d2688227c82baed0ebbaa635cc2e # -> 0.9.5

# QMutpy
# ================
QMUTPY_DIR="/src/qmutpy"
# Remove any previous file and directory
rm -rf "$QMUTPY_DIR"
git clone https://github.com/danielfobooss/mutpy.git "$QMUTPY_DIR"
cd "$QMUTPY_DIR"
git checkout 13ab3845b26a18510bf3e0bddd529187f0b86b7
