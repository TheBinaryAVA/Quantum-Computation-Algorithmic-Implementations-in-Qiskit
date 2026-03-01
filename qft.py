from qiskit import QuantumCircuit
from qiskit.circuit.library import QFT

def main():
    qc = QuantumCircuit(3)
    qc.h([0, 1, 2])

    qft = QFT(3)
    qc.append(qft, [0, 1, 2])

    print(qc.draw())

if __name__ == "__main__":
    main()
