import random
from qiskit import QuantumCircuit

def main():
    key_length = 5
    alice_bits = [random.randint(0,1) for _ in range(key_length)]
    alice_bases = [random.randint(0,1) for _ in range(key_length)]

    qc = QuantumCircuit(key_length, key_length)

    for i in range(key_length):
        if alice_bits[i] == 1:
            qc.x(i)
        if alice_bases[i] == 1:
            qc.h(i)

    qc.measure(range(key_length), range(key_length))

    print("Alice bits:", alice_bits)
    print("Alice bases:", alice_bases)

if __name__ == "__main__":
    main()
