from qiskit_algorithms import VQE
from qiskit.primitives import Estimator
from qiskit.circuit.library import TwoLocal
from qiskit.quantum_info import Pauli
from qiskit_algorithms.optimizers import COBYLA

def main():
    operator = Pauli("ZZ")
    ansatz = TwoLocal(2, ['ry', 'rz'], 'cx', reps=1)

    vqe = VQE(Estimator(), ansatz, optimizer=COBYLA())
    result = vqe.compute_minimum_eigenvalue(operator)

    print("VQE Eigenvalue:", result.eigenvalue)

if __name__ == "__main__":
    main()
