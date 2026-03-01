from qiskit import QuantumCircuit, Aer, transpile

def main():
    qc = QuantumCircuit(2, 2)
    qc.h([0, 1])

    # Oracle marking |11>
    qc.cz(0, 1)

    # Diffusion operator
    qc.h([0, 1])
    qc.x([0, 1])
    qc.cz(0, 1)
    qc.x([0, 1])
    qc.h([0, 1])

    qc.measure([0, 1], [0, 1])

    simulator = Aer.get_backend('aer_simulator')
    result = simulator.run(transpile(qc, simulator)).result()
    print("Grover Result:", result.get_counts())

if __name__ == "__main__":
    main()
