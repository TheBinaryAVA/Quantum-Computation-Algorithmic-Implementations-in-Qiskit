from qiskit_algorithms import Shor

def main():
    shor = Shor()
    result = shor.factor(N=15)
    print("Shor Factors:", result.factors)

if __name__ == "__main__":
    main()
