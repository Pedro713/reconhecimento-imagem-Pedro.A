# Explicação da Função `eh_primo`

## Visão Geral

Este código implementa uma função para verificar se um número é primo em Python.

## Código Fonte

```python
def eh_primo(n):
    """Verifica se um número é primo."""
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True
```

## Explicação Linha por Linha

### Definição da Função
```python
def eh_primo(n):
```
- Define uma função chamada `eh_primo` que recebe um parâmetro `n`
- O nome em português facilita a compreensão para falantes de português

### Docstring
```python
    """Verifica se um número é primo."""
```
- Documentação que descreve o propósito da função
- Aparece quando alguém usa `help(eh_primo)` ou em ferramentas de IDE

### Primeira Condição
```python
    if n < 2:
        return False
```
- Números menores que 2 não são primos
- 1 não é considerado número primo por definição matemática

### Loop de Verificação
```python
    for i in range(2, int(n ** 0.5) + 1):
```
- `range(2, int(n ** 0.5) + 1)` gera números de 2 até a raiz quadrada de `n`
- **Otimização**: Não precisamos verificar além da raiz quadrada
- Se um número tem um divisor maior que sua raiz quadrada, também terá um menor

### Verificação de Divisibilidade
```python
        if n % i == 0:
            return False
```
- `n % i` retorna o resto da divisão de `n` por `i`
- Se o resto for 0, `i` é um divisor de `n`
- Encontrou um divisor → número não é primo → retorna `False`

### Retorno Final
```python
    return True
```
- Se o loop terminar sem encontrar divisores, o número é primo
- Retorna `True`

## Complexidade

- **Tempo**: O(√n) — gracias à otimização da raiz quadrada
- **Espaço**: O(1) — usa apenas memória constante

## Exemplos de Uso

```python
print(eh_primo(7))   # True
print(eh_primo(10))  # False
print(eh_primo(2))   # True
print(eh_primo(1))   # False
```