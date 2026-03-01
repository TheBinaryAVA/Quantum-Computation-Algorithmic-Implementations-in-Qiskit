from qiskit import QuantumCircuit, Aer, transpile

def main():
    qc = QuantumCircuit(3, 3)
    qc.h(0)

    qc.h(1)
    qc.cx(1, 2)

    qc.cx(0, 1)
    qc.h(0)

    qc.measure([0, 1], [0, 1])
    qc.cx(1, 2)
    qc.cz(0, 2)

    qc.measure(2, 2)

    simulator = Aer.get_backend('aer_simulator')
    result = simulator.run(transpile(qc, simulator)).result()
    print("Teleportation Result:", result.get_counts())

if __name__ == "__main__":
    main()
