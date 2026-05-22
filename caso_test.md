# Documento de Casos de Teste — Calculadora

**Módulo:** `src/calculadora/operacoes.py`  
**Arquivo de testes:** `tests/test_operacoes.py`  
**Framework:** pytest

---

## Funções testadas

| Função | Descrição |
|---|---|
| `somar(a, b)` | Retorna a soma de dois números |
| `subtrair(a, b)` | Retorna a subtração de dois números |
| `multiplicar(a, b)` | Retorna a multiplicação de dois números |
| `dividir(a, b)` | Retorna a divisão; lança `ValueError` se `b == 0` |

---

## Casos de Teste

---

### CT-01 — Soma de números positivos

| Campo | Detalhe |
|---|---|
| **ID** | CT-01 |
| **Função testada** | `somar` |
| **Objetivo** | Verificar se a soma de dois inteiros positivos retorna o resultado correto |
| **Entradas** | `a = 2`, `b = 3` |
| **Resultado esperado** | `5` |
| **Técnica** | Igualdade direta (`assert ==`) |
| **Tipo** | Caso normal (caminho feliz) |

```python
def test_somar_positivos():
    assert somar(2, 3) == 5
```

---

### CT-02 — Soma de números negativos

| Campo | Detalhe |
|---|---|
| **ID** | CT-02 |
| **Função testada** | `somar` |
| **Objetivo** | Verificar se a soma funciona corretamente com números negativos |
| **Entradas** | `a = -1`, `b = -4` |
| **Resultado esperado** | `-5` |
| **Técnica** | Igualdade direta (`assert ==`) |
| **Tipo** | Caso de fronteira (valores negativos) |

```python
def test_somar_negativos():
    assert somar(-1, -4) == -5
```

---

### CT-03 — Multiplicação de inteiros

| Campo | Detalhe |
|---|---|
| **ID** | CT-03 |
| **Função testada** | `multiplicar` |
| **Objetivo** | Verificar se a multiplicação de dois inteiros positivos retorna o produto correto |
| **Entradas** | `a = 3`, `b = 7` |
| **Resultado esperado** | `21` |
| **Técnica** | Igualdade direta (`assert ==`) |
| **Tipo** | Caso normal (caminho feliz) |

```python
def test_multiplicar():
    assert multiplicar(3, 7) == 21
```

---

### CT-04 — Divisão com resultado de ponto flutuante

| Campo | Detalhe |
|---|---|
| **ID** | CT-04 |
| **Função testada** | `dividir` |
| **Objetivo** | Verificar se a divisão que gera um resultado não-exato é comparada corretamente usando tolerância |
| **Entradas** | `a = 1`, `b = 3` |
| **Resultado esperado** | Aproximadamente `0.333` (tolerância `±0.001`) |
| **Técnica** | `pytest.approx` com `abs=1e-3` |
| **Tipo** | Caso de ponto flutuante |

> **Por que usar `pytest.approx`?**  
> Em Python, `1/3` retorna `0.3333333...` — uma dízima periódica. Comparar diretamente com `== 0.333` falharia por causa da representação binária de ponto flutuante. O `pytest.approx` define uma margem de tolerância aceitável.

```python
def test_dividir_resultado_float():
    assert dividir(1, 3) == pytest.approx(0.333, abs=1e-3)
```

---

### CT-05 — Divisão por zero lança exceção

| Campo | Detalhe |
|---|---|
| **ID** | CT-05 |
| **Função testada** | `dividir` |
| **Objetivo** | Verificar se a função lança `ValueError` ao tentar dividir por zero |
| **Entradas** | `a = 10`, `b = 0` |
| **Resultado esperado** | Exceção do tipo `ValueError` com mensagem contendo `"Divisao por zero"` |
| **Técnica** | `pytest.raises(ValueError, match=...)` |
| **Tipo** | Caso de erro / tratamento de exceção |

> **Por que testar exceções?**  
> Garantir que o código falha de forma controlada e previsível é tão importante quanto garantir que ele funciona corretamente.

```python
def test_dividir_por_zero_levanta_excecao():
    with pytest.raises(ValueError, match="Divisao por zero"):
        dividir(10, 0)
```

---

### CT-06 — Soma com mensagem de falha personalizada

| Campo | Detalhe |
|---|---|
| **ID** | CT-06 |
| **Função testada** | `somar` |
| **Objetivo** | Verificar a soma e demonstrar o uso de mensagem customizada no `assert` |
| **Entradas** | `a = 5`, `b = 5` |
| **Resultado esperado** | `10` |
| **Técnica** | `assert <condição>, <mensagem>` |
| **Tipo** | Caso normal com diagnóstico aprimorado |

> **Por que usar mensagem no `assert`?**  
> Quando o teste falha, a mensagem aparece no relatório do pytest, facilitando o diagnóstico sem precisar depurar.

```python
def test_somar_com_mensagem():
    resultado = somar(5, 5)
    assert resultado == 10, f"Esperava 10, obteve {resultado}"
```

---

## Resumo das técnicas utilizadas

| Técnica | Quando usar |
|---|---|
| `assert a == b` | Comparação de valores exatos (inteiros, strings, booleanos) |
| `assert a == b, "mensagem"` | Quando uma mensagem de diagnóstico clara ajuda na depuração |
| `pytest.approx(valor, abs=...)` | Comparação de números de ponto flutuante com tolerância |
| `pytest.raises(ExcecaoEsperada, match=...)` | Verificar que uma função lança a exceção correta |

---

## Como executar os testes

A partir da raiz do projeto (`meu-projeto-pytest/`):

```bash
# Rodar todos os testes
pytest

# Rodar com detalhes de cada caso
pytest -v

# Rodar um teste específico
pytest tests/test_operacoes.py::test_dividir_por_zero_levanta_excecao
```

---

## Resultado esperado ao rodar `pytest -v`

```
tests/test_operacoes.py::test_somar_positivos                    PASSED
tests/test_operacoes.py::test_somar_negativos                    PASSED
tests/test_operacoes.py::test_multiplicar                        PASSED
tests/test_operacoes.py::test_dividir_resultado_float            PASSED
tests/test_operacoes.py::test_dividir_por_zero_levanta_excecao   PASSED
tests/test_operacoes.py::test_somar_com_mensagem                 PASSED

6 passed in 0.XXs
```