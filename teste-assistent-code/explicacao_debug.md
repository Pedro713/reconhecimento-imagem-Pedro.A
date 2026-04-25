# Explicação dos Erros no Código `debug.py`

## Visão Geral

Este código calcula o total de uma compra com 3 itens, aplicando imposto e desconto. Foram identificados **5 erros** que impediam a execução.

---

## Erros Identificados e Correções

### Erro 1: String sem aspas

**Linha original:**
```python
item1 = float(input(Preço do item 1? ))
```

**Problema:** A string `Preço do item 1?` estava sem aspas, causando `SyntaxError`.

**Correção:**
```python
item1 = float(input("Preço do item 1? "))
```

---

### Erro 2: Input do desconto como string

**Linha original:**
```python
desconto_cupom = (input("Você tem um cupom de desconto? (Digite o percentual ou 0): "))
```

**Problema:** O `input()` retorna uma **string**, mas estava sendo usado em operações matemáticas (`desconto_cupom / 100`). Isso causaria `TypeError`.

**Correção:**
```python
desconto_cupom = float(input("Você tem um cupom de desconto? (Digite o percentual ou 0): "))
```

---

### Erro 3: Print sem f-string

**Linha original:**
```python
print(" Item 2:        R$ {total_item2:.2f}")
```

**Problema:** A string estava entre aspas normais (`""`), não usando f-string, então as variáveis não eram interpretadas.

**Correção:**
```python
print(f" Item 2:        R$ {total_item2:.2f}")
```

---

### Erro 4: Indentação do if

**Linha original:**
```python
if desconto_cupom > 0: 
print(f" Desconto ({desconto_cupom:.0f}%): -R$ {desconto:.2f}")
```

**Problema:** O `print()` dentro do `if` não estava indentado, causando `IndentationError`.

**Correção:**
```python
if desconto_cupom > 0:
    print(f" Desconto ({desconto_cupom:.0f}%): -R$ {desconto:.2f}")
```

---

### Erro 5: Parênteses desnecessários

**Linha original:**
```python
desconto_cupom = (input("Você tem um cupom de desconto? (Digite o percentual ou 0): "))
```

**Problema:** Parênteses extras ao redor do `input()` — não causa erro, mas é má prática.

**Correção:** Remover parênteses extras (já corrigido no Erro 2).

---

## Resumo dos Erros

| # | Linha | Erro | Tipo |
|---|-------|------|------|
| 1 | 7 | String sem aspas | `SyntaxError` |
| 2 | 21 | `input()` sem conversão para `float` | `TypeError` |
| 3 | 35 | Print sem f-string | Variável não interpretada |
| 4 | 39-40 | If sem indentação | `IndentationError` |
| 5 | 21 | Parênteses extras | Má prática |

---

## Código Corrigido

```python
#                                      CÓDIGO COM ERROS                           
# ENTRADA DE DADOS
cliente = input("Qual é seu nome? ")

qtd1 = int(input("Quantidade do item 1: "))
item1 = float(input("Preço do item 1? "))

qtd2 = int(input("Quantidade do item 2: "))
item2 = float(input("Preço do item 2? "))

qtd3 = int(input("Quantidade do item 3: "))
item3 = float(input("Preço do item 3? "))

# CÁLCULOS DOS ITENS
total_item1 = qtd1 * item1
total_item2 = qtd2 * item2
total_item3 = qtd3 * item3

subtotal = total_item1 + total_item2 + total_item3
imposto = subtotal * 0.10

# DESCONTO
desconto_cupom = float(input("Você tem um cupom de desconto? (Digite o percentual ou 0): "))
desconto = subtotal * (desconto_cupom / 100)

# TOTAL FINAL
total = subtotal + imposto - desconto

# EXIBIÇÃO
linha = "=" * 31
separador = "-" * 31

print(linha)
print(f" Cliente: {cliente}")
print(linha)
print(f" Item 1:        R$ {total_item1:.2f}")
print(f" Item 2:        R$ {total_item2:.2f}")
print(f" Item 3:        R$ {total_item3:.2f}")
print(separador)
print(f" Subtotal:      R$ {subtotal:.2f}")
print(f" Imposto (10%): R$ {imposto:.2f}")

if desconto_cupom > 0:
    print(f" Desconto ({desconto_cupom:.0f}%): -R$ {desconto:.2f}")

print(linha)
print(f" TOTAL:         R$ {round(total, 2):.2f}")
print(linha)
```