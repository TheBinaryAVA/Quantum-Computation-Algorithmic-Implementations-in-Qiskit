from qiskit import QuantumCircuit, Aer, transpile

def main():
    qc = QuantumCircuit(3, 2)
    qc.x(2)
    qc.h(range(3))

    # Balanced oracle example
    qc.cx(0, 2)
    qc.cx(1, 2)

    qc.h([0, 1])
    qc.measure([0, 1], [0, 1])

    simulator = Aer.get_backend('aer_simulator')
    result = simulator.run(transpile(qc, simulator)).result()
    print("Deutsch-Jozsa Result:", result.get_counts())

if __name__ == "__main__":
    main()
