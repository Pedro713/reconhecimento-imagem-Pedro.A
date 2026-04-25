"""
Módulo para verificação de números primos.

Fornece funções utilitárias para determinar se um número é primo.
"""


def is_prime(number: int) -> bool:
    """
    Verifica se um número é primo.

    Args:
        number: Número inteiro a ser verificado.

    Returns:
        True se o número for primo, False caso contrário.

    Raises:
        ValueError: Se o número for negativo.
    """
    if number < 0:
        raise ValueError("Número negativo não pode ser verificado")
    if number < 2:
        return False

    return _has_no_divisors(number)


def _has_no_divisors(number: int) -> bool:
    """
    Verifica se um número não possui divisores além de 1 e ele mesmo.

    Args:
        number: Número a ser verificado.

    Returns:
        True se não possui divisores, False caso contrário.
    """
    sqrt_limit = int(number ** 0.5)

    for divisor in range(2, sqrt_limit + 1):
        if number % divisor == 0:
            return False

    return True


def get_primes_in_range(start: int, end: int) -> list[int]:
    """
    Retorna uma lista de números primos em um intervalo.

    Args:
        start: Início do intervalo (inclusivo).
        end: Fim do intervalo (inclusivo).

    Returns:
        Lista de números primos no intervalo especificado.
    """
    return [n for n in range(start, end + 1) if is_prime(n)]


# Testes
if __name__ == "__main__":
    numeros = [1, 2, 3, 4, 5, 17, 18, 19, 20]

    for num in numeros:
        resultado = "primo" if is_prime(num) else "não primo"
        print(f"{num} é {resultado}")