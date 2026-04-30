# Projeto de Assistência de Programação

Um projeto educacional voltado para prática e aprendizado de boas práticas de programação em Python, com foco em otimização, refatoração e debugging.

## 📋 Descrição do Projeto

Este projeto contém exemplos práticos de conceitos fundamentais como:
- ✅ Verificação de números primos com otimização
- 🔄 Refatoração de código (antes e depois)
- 🐛 Debugging com erros propositais para aprendizado
- 📚 Boas práticas de documentação
- 💡 Type hints e docstrings no padrão Google

## 📁 Estrutura do Projeto

```
test-assistent-programing/
├── README.md                  # Este arquivo
├── nun_primo.py              # Implementação de verificação de números primos
├── explicacao_num_primo.md   # Documentação detalhada da função is_prime
├── refatoracao.py            # Exemplo de código refatorado
├── icacao_refatoracao.md     # Análise de refatoração (antes e depois)
└── debug.py                  # Código com erros propositais para prática
```

## 🚀 Como Usar

### 1. Verificação de Números Primos

O arquivo `nun_primo.py` contém uma implementação otimizada de verificação de números primos.

**Uso:**
```bash
python nun_primo.py
```

**Exemplo de Entrada:**
```
Digite um número inteiro: 17
```

**Saída:**
```
17 é um número primo.
```

**Características da Implementação:**
- Uso de `math.sqrt()` para otimização
- Type hints para melhor tipagem
- Docstring no padrão Google
- Tratamento de erros de entrada

### 2. Refatoração e Estatísticas

O arquivo `refatoracao.py` contém uma função refatorada que calcula estatísticas de uma lista de números.

**Uso:**
```bash
python refatoracao.py
```

**O que a função faz:**
- Calcula a soma total
- Calcula a média
- Encontra o valor máximo
- Encontra o valor mínimo

**Saída Esperada:**
```
Total: 346
Mean: 34.6
Maximum: 89
Minimum: 2
```

### 3. Debugging e Tratamento de Erros

O arquivo `debug.py` contém exemplos com **8 erros propositais** para prática de debugging:

**Erros Inclusos:**
1. Divisão por zero com lista vazia
2. Erro de sintaxe (falta de dois-pontos)
3. Erro de tipo (concatenar string com inteiro)
4. Exceção não tratada
5. Erro de lógica em fórmula
6. Divisão por zero sem validação
7. IndexError por índice fora do intervalo
8. IndexError por acesso a lista com poucos elementos

**Uso Recomendado:**
Execute o arquivo e identifique os erros:
```bash
python debug.py
```

## 📚 Documentação Complementar

### Explicação de Números Primos
O arquivo `explicacao_num_primo.md` contém:
- Definição de número primo
- Explicação do algoritmo utilizado
- Análise de cada decisão de implementação
- Otimizações aplicadas

### Análise de Refatoração
O arquivo `icacao_refatoracao.md` demonstra:
- **Código Original**: Versão com problemas
- **Problemas Identificados**: 
  - Nomes não descritivos
  - Loops desnecessários
  - Falta de documentação
  - Legibilidade comprometida
- **Código Refatorado**: Versão melhorada
- **Benefícios Alcançados**

## 🎯 Conceitos Abordados

| Conceito | Arquivo | Descrição |
|----------|---------|-----------|
| **Algoritmo de Primalidade** | `nun_primo.py` | Técnica otimizada para verificar números primos |
| **Type Hints** | `nun_primo.py` | Anotações de tipo para melhor tipagem estática |
| **Docstrings** | `nun_primo.py` | Documentação no padrão Google |
| **Refatoração** | `refatoracao.py` | Melhorias de código mantendo funcionalidade |
| **Built-in Functions** | `refatoracao.py` | Uso de `sum()`, `max()`, `min()` |
| **Tratamento de Erros** | `debug.py` | Exemplos de erros comuns e como evitá-los |

## 🔍 Análise de Desempenho

### Otimização em `nun_primo.py`

A função `is_prime()` utiliza várias otimizações:

1. **Eliminação de casos especiais**: Verifica 1, 2 e números pares rapidamente
2. **Redução do intervalo**: Itera apenas até √n em vez de n
3. **Incremento em passos**: Usa passo 2 para pular números pares
4. **Finalização antecipada**: Retorna `False` assim que encontra um divisor

**Complexidade**: O(√n) time, O(1) space

### Comparação de Abordagens

**Abordagem Original (debug.py):**
```python
# ❌ Abordagem Ineficiente
for i in range(2, n):
    if n % i == 0:
        return False
```
Complexidade: O(n)

**Abordagem Otimizada (nun_primo.py):**
```python
# ✅ Abordagem Eficiente
for i in range(3, int(math.sqrt(n)) + 1, 2):
    if n % i == 0:
        return False
```
Complexidade: O(√n)

## 📝 Exemplo Completo de Uso

```python
from nun_primo import is_prime

# Testando a função
numeros_para_testar = [2, 4, 17, 20, 97, 100]

for num in numeros_para_testar:
    resultado = is_prime(num)
    print(f"{num}: {'Primo' if resultado else 'Não primo'}")

# Saída:
# 2: Primo
# 4: Não primo
# 17: Primo
# 20: Não primo
# 97: Primo
# 100: Não primo
```

## 🛠️ Requisitos

- Python 3.7+
- Nenhuma dependência externa

## 💡 Boas Práticas Aplicadas

✅ **Nomes Descritivos**: Funções e variáveis com nomes claros  
✅ **Documentação**: Docstrings completas  
✅ **Type Hints**: Anotações de tipo  
✅ **Tratamento de Erros**: Validações apropriadas  
✅ **Código Limpo**: Evita loops desnecessários  
✅ **Eficiência**: Algoritmos otimizados  
✅ **Padrão PEP 8**: Segue convenções Python  

## 🎓 Objetivos de Aprendizado

Ao trabalhar com este projeto, você aprenderá sobre:

1. **Algoritmos Otimizados**: Como implementar soluções eficientes
2. **Refatoração**: Técnicas para melhorar código existente
3. **Debugging**: Como identificar e corrigir erros
4. **Boas Práticas**: Padrões Python recomendados
5. **Documentação**: Como documentar código adequadamente
6. **Type Safety**: Benefícios de type hints em Python

## 📖 Referências

- [PEP 8 - Style Guide for Python Code](https://www.python.org/dev/peps/pep-0008/)
- [Google Python Style Guide](https://google.github.io/styleguide/pyguide.html)
- [Type Hints in Python](https://docs.python.org/3/library/typing.html)

## 🤝 Contribuição

Este é um projeto educacional. Sinta-se livre para:
- Adicionar novos exemplos
- Melhorar a documentação
- Corrigir os erros propositais e documentar as correções
- Expandir com mais conceitos

## 📄 Licença

Este projeto é fornecido como material educacional.

---

**Última Atualização**: Abril de 2026  
**Status**: Ativo e em desenvolvimento
