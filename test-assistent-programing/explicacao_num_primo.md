A função `is_prime(n: int) -> bool` verifica se um número inteiro `n` é primo. Um número primo é maior que 1 e só divisível por 1 e por ele mesmo.

Como funciona:
- Importa o módulo `math` para usar `math.sqrt` em vez de `n**0.5`, melhorando a clareza.
- Inclui anotações de tipo (`n: int` para entrada, `-> bool` para retorno) para melhor legibilidade e verificação estática.
- Possui uma docstring explicando o propósito da função.
- Se `n <= 1`, retorna `False` (não é primo).
- Se `n == 2`, retorna `True` (2 é primo).
- Se `n` for par e maior que 2, retorna `False` (pares maiores que 2 não são primos).
- Para outros casos, verifica divisibilidade por números ímpares de 3 até a raiz quadrada de `n` (inclusive), usando um loop `for` com passo 2 e `math.sqrt`.
- Se encontrar um divisor, retorna `False`; caso contrário, retorna `True`.

Quando o script é executado diretamente (`if __name__ == "__main__"`), solicita ao usuário que digite um número inteiro. Em seguida, verifica se o número é primo usando a função `is_prime` e imprime uma mensagem indicando se o número é primo ou não. Inclui tratamento de erro para entrada inválida.