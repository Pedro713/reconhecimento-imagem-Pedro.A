# Explicação da Função `is_prime`

## Visão Geral

Este código implementa um módulo para verificação de números primos em Python, seguindo os princípios de **Clean Code**.

## Código Fonte

```python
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
```

## Princípios de Clean Code Aplicados

### 1. Nomes Significativos

| Antes | Depois | Justificativa |
|-------|--------|---------------|
| `eh_primo(n)` | `is_prime(number)` | Nomes em inglês seguem convenção Python |
| `n` | `number` | Parâmetros com nomes descritivos |
| `i` | `divisor` | Variável com propósito claro |

### 2. Docstrings Completas

- Tipo de argumento especificado
- Valor de retorno documentado
- Exceções levantadas descritas
- Formato Google Style

### 3. Funções Pequenas e Focadas

- `is_prime()`: Função principal pública
- `_has_no_divisors()`: Função auxiliar privada (prefixo `_`)
- `get_primes_in_range()`: Função adicional utilitária

### 4. Type Hints

```python
def is_prime(number: int) -> bool:
def get_primes_in_range(start: int, end: int) -> list[int]:
```

### 5. Tratamento de Erros

```python
if number < 0:
    raise ValueError("Número negativo não pode ser verificado")
```

## Estrutura do Módulo

```
num_primos.py
├── is_prime()           # Função principal pública
├── _has_no_divisors()   # Função auxiliar privada
└── get_primes_in_range() # Função utilitária bônus
```

## Complexidade

- **Tempo**: O(√n) — otimização com raiz quadrada
- **Espaço**: O(1) — memória constante

## Exemplos de Uso

```python
from num_primos import is_prime, get_primes_in_range

# Verificar um número
print(is_prime(7))    # True
print(is_prime(10))   # False

# Obter primos em um intervalo
print(get_primes_in_range(1, 20))
# [2, 3, 5, 7, 11, 13, 17, 19]
```