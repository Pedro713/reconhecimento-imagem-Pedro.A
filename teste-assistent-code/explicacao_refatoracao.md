# Explicação do Código `refatoracao.py`

## Visão Geral

Este código calcula estatísticas básicas de uma lista de números: **total**, **média**, **maior** e **menor** valor.

## Código Fonte

```python
def c(l):
    t=0
    for i in range(len(l)):
        t=t+l[i]
    m=t/len(l)
    mx=l[0]
    mn=l[0]
    for i in range(len(l)):
        if l[i]>mx:
            mx=l[i]
        if l[i]<mn:
            mn=l[i]
    return t,m,mx,mn

x=[23,7,45,2,67,12,89,34,56,11]
a,b,c2,d=c(x)
print("total:",a)
print("media:",b)
print("maior:",c2)
print("menor:",d)
```

## Explicação Linha por Linha

### Definição da Função

```python
def c(l):
```
- Define uma função chamada `c` (nome muito curto e sem significado)
- Recebe um parâmetro `l` (também muito curto — deveria ser `lista` ou `numbers`)

---

### Cálculo do Total

```python
    t=0
```
- Inicializa a variável `t` (total) com zero
- `t` deveria chamar-se `total` ou `soma`

```python
    for i in range(len(l)):
        t=t+l[i]
```
- Loop que percorre todos os índices da lista
- `range(len(l))` gera: 0, 1, 2, 3, ..., 9 (para lista de 10 elementos)
- `l[i]` acessa cada elemento da lista
- Acumula cada elemento em `t`

---

### Cálculo da Média

```python
    m=t/len(l)
```
- Calcula a média dividindo o total pelo número de elementos
- `len(l)` retorna o tamanho da lista (10 neste caso)
- `m` deveria chamar-se `media` ou `media_aritmetica`

---

### Inicialização de Máximo e Mínimo

```python
    mx=l[0]
    mn=l[0]
```
- Define o primeiro elemento como valor inicial máximo (`mx`)
- Define o primeiro elemento como valor inicial mínimo (`mn`)
- `mx` = máximo, `mn` = mínimo

---

### Loop para Encontrar Máximo e Mínimo

```python
    for i in range(len(l)):
        if l[i]>mx:
            mx=l[i]
        if l[i]<mn:
            mn=l[i]
```
- Percorre todos os elementos da lista
- **Para máximo**: se o elemento atual for maior que `mx`, atualiza `mx`
- **Para mínimo**: se o elemento atual for menor que `mn`, atualiza `mn`

---

### Retorno da Função

```python
    return t,m,mx,mn
```
- Retorna 4 valores: total, média, máximo, mínimo
- Python empacota esses valores em uma tupla

---

### Criação da Lista

```python
x=[23,7,45,2,67,12,89,34,56,11]
```
- Cria uma lista `x` com 10 números inteiros

---

### Desempacotamento de Valores

```python
a,b,c2,d=c(x)
```
- Chama a função `c` passando a lista `x`
- Desempacota os 4返回值 em 4 variáveis:
  - `a` = total (334)
  - `b` = média (33.4)
  - `c2` = máximo (89)
  - `d` = mínimo (2)

---

### Impressão dos Resultados

```python
print("total:",a)
print("media:",b)
print("maior:",c2)
print("menor:",d)
```
- Imprime cada estatística com seu rótulo

---

## Saída Esperada

```
total: 334
media: 33.4
maior: 89
menor: 2
```

---

## Problemas do Código (para refatoração)

| Problema | Solução |
|----------|---------|
| Nomes de variáveis incompreensíveis (`c`, `l`, `t`, `m`, `mx`, `mn`) | Usar nomes descritivos |
| Função com múltiplas responsabilidades | Separar em funções individuais |
| Falta de type hints | Adicionar anotações de tipo |
| Sem docstrings | Adicionar documentação |
| Variável `c2` para evitar sobrescrever `c` | Renomear adequadamente |