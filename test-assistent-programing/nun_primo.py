import math

def is_prime(n: int) -> bool:
    """
    Check if a number is prime.

    A prime number is greater than 1 with no divisors other than 1 and itself.
    """
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        if n % i == 0:
            return False
    return True

if __name__ == "__main__":
    try:
        num = int(input("Digite um número inteiro: "))
        if is_prime(num):
            print(f"{num} é um número primo.")
        else:
            print(f"{num} não é um número primo.")
    except ValueError:
        print("Por favor, digite um número inteiro válido.")