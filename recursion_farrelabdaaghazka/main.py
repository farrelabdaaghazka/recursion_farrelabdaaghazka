from solver import RecursionSolver

def main():
    solve = RecursionSolver()

    print("--- Soal 1: Power Function ---")
    print(f"Hasil 2^10: {solve.power(2, 10)}")

    print("\n--- Soal 2: Count Down ---")
    solve.countdown(5)

    print("\n--- Soal 3: Check Palindrome ---")
    print(f"Apakah 'Katak' palindrome? {solve.is_palindrome('Katak')}")


if __name__ == "__main__":
    main()