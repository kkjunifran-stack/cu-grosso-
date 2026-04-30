import math

def is_prime(n: int) -> bool:
    """Verifica se um número é primo.
    
    Um número primo é maior que 1 e possui como divisores apenas 1 e ele mesmo.
    
    Args:
        n: Um número inteiro para verificação.
        
    Returns:
        True se o número é primo, False caso contrário.
        
    Examples:
        >>> is_prime(2)
        True
        >>> is_prime(4)
        False
        >>> is_prime(17)
        True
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