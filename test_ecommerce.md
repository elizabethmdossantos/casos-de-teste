# Documento de Casos de Teste — E-commerce (Gestão de Produtos e Logs)

**Módulo:** `src/ecommerce/sistema.py`  
**Arquivo de testes:** `tests/test_ecommerce.py`  
**Framework:** pytest

---

## Funções e Fixtures Testadas

| Componente | Tipo | Descrição |
|---|---|---|
| `db_produtos` | Fixture (`function`) | Cria/limpa a tabela de produtos. Garante isolamento total entre os testes. |
| `db_logs` | Fixture (`session`) | Cria/limpa a tabela de auditoria uma única vez. Compartilha os dados na sessão. |
| `test_inserir_produto` | Teste | Valida a inserção e recuperação de um produto no banco. |
| `test_banco_produtos_vazio` | Teste | Garante que o escopo `function` limpou o banco para o próximo teste. |
| `test_registrar_log` | Teste | Valida a inserção de um registro na tabela de auditoria. |
| `test_logs_compartilhados` | Teste | Garante que o escopo `session` manteve os logs do teste anterior. |

---

## Casos de Teste

---

### CT-01 — Inserção de produto com sucesso

| Campo | Detalhe |
|---|---|
| **ID** | CT-01 |
| **Função testada** | `test_inserir_produto` |
| **Objetivo** | Verificar se um produto é inserido corretamente e se os dados persistidos correspondem às entradas |
| **Entradas** | `nome = 'sorvete'`, `preco = 10.00` |
| **Resultado esperado** | Registro recuperado com sucesso contendo exatamente o nome e preço enviados |
| **Técnica** | Igualdade direta (`assert ==`) após `execute()` e `fetchone()` |
| **Tipo** | Caso normal (caminho feliz) |

```python
def test_inserir_produto(db_produtos):
    db_produtos.execute(
        'INSERT INTO produtos (nome, preco) VALUES (?, ?)',
        ('sorvete', 10.00)
    )
    db_produtos.commit()

    row = db_produtos.execute(
        "SELECT nome, preco FROM produtos WHERE nome = 'sorvete'"
    ).fetchone()

    assert row[0] == 'sorvete'
    assert row[1] == 10.00
```

### CT-02 — Validação de isolamento do banco de produtos

| Campo | Detalhe |
|---|---|
| **ID** | CT-02 |
| **Função testada** | `test_banco_produtos_vazio` |
| **Objetivo** | Garantir que a fixture db_produtos limpa o banco a cada novo teste (escopo function) |
| **Entradas** | Nenhuma (banco deve iniciar limpo) |
| **Resultado esperado** | A contagem de registros na tabela produtos deve ser igual a 0 |
| **Técnica** | Contagem de registros (SELECT COUNT(*)) e igualdade direta |
| **Tipo** | Caso de validação de ambiente / isolamento |

```python
def test_banco_produtos_vazio(db_produtos):
    count = db_produtos.execute('SELECT COUNT(*) FROM produtos').fetchone()[0]

    assert count == 0
```

### CT-03 — Registro de log de auditoria

| Campo | Detalhe |
|---|---|
| **ID** | CT-03 |
| **Função testada** | `test_registrar_log` |
| **Objetivo** | Verificar se um evento de auditoria é gravado com sucesso no banco de logs |
| **Entradas** | evento = 'Produto inserido' |
| **Resultado esperado** | Registro de log recuperado contendo exatamente a mensagem enviada |
| **Técnica** | Igualdade direta (assert ==) em string contida no banco |
| **Tipo** | Caso normal (caminho feliz) |

```python
def test_registrar_log(db_logs):
    db_logs.execute(
        'INSERT INTO auditoria (evento) VALUES (?)',
        ('Produto inserido',)
    )
    db_logs.commit()

    row = db_logs.execute(
        "SELECT evento FROM auditoria WHERE evento = 'Produto inserido'"
    ).fetchone()

    assert row[0] == 'Produto inserido'
```

### CT-04 — Persistência e acúmulo de logs compartilhados

| Campo | Detalhe |
|---|---|
| **ID** | CT-04 |
| **Função testada** | `ttest_logs_compartilhados` |
| **Objetivo** | Garantir que a fixture db_logs mantém os dados acumulados durante toda a execução (escopo session) |
| **Entradas** | Nenhuma (depende do estado gerado pelo CT-03) |
| **Resultado esperado** | A contagem de logs deve ser maior ou igual a 1 |
| **Técnica** | Comparação de maior ou igual (assert >=) |
| **Tipo** | Caso de validação de persistência / sessão |

```python
def test_logs_compartilhados(db_logs):
    count = db_logs.execute('SELECT COUNT(*) FROM auditoria').fetchone()[0]

    assert count >= 1
```

## Resumo das técnicas utilizadas

| Técnica | Quando usar |
|---|---|
| Fixture scope="function" | Quando cada teste precisa de um estado limpo e 100% isolado (ex: tabela de produtos). |
| Fixture scope="session" | Quando os dados devem acumular ou o custo de criar a estrutura é alto (ex: auditoria/logs). |
| assert count == 0 | Para certificar-se de que limpezas de teardown ou reinicializações funcionaram. |
| assert count >= 1 | Para testar comportamento incremental e persistência em lote. |


## Como executar os testes

```python
pytest -v -s tests/test_ecommerce.py
```

## Resultado esperado ao rodar pytest -v -s

```python
tests/test_ecommerce.py::test_inserir_produto PASSED
tests/test_ecommerce.py::test_banco_produtos_vazio PASSED
tests/test_ecommerce.py::test_registrar_log PASSED
tests/test_ecommerce.py::test_logs_compartilhados PASSED

4 passed in 0.XXs
```