# GeekStore - Automação de Testes (AP2)

## Descrição do Projeto

O GeekStore é uma aplicação web de e-commerce desenvolvida com Flask e SQLite. Este projeto foi refatorado e complementado com uma suíte completa de testes automatizados, seguindo os requisitos propostos na atividade AP2 da disciplina de Automação de Testes.

O objetivo foi garantir a qualidade da aplicação por meio de testes de unidade, integração, comportamento, contrato de API e testes end-to-end, além da configuração de uma pipeline de Integração Contínua utilizando GitHub Actions.

---

## Tecnologias Utilizadas

### Backend

* Python 3.10+
* Flask
* SQLite

### Testes

* Pytest
* Pytest-Cov
* Pytest-BDD
* Tavern
* Selenium WebDriver
* unittest.mock

### Integração Contínua

* GitHub Actions

---

## Estrutura do Projeto

```text
AUTOMACAO_TESTES_AP2/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── services/
│   ├── pagamento.py
│   └── pedido_service.py
│
├── templates/
│   └── index.html
│
├── tests/
│   ├── features/
│   │   └── compra_sucesso.feature
│   │
│   ├── steps/
│   │   └── test_compra_steps.py
│   │
│   ├── conftest.py
│   ├── test_app.py
│   ├── test_unitario.py
│   ├── test_integracao_db.py
│   ├── test_e2e.py
│   └── tests.tavern.yaml
│
├── app.py
├── database.py
├── requirements.txt
├── pytest.ini
└── README.md
```

---

## Funcionalidades Testadas

### Testes Unitários

Validação das regras de negócio relacionadas ao processamento de compras:

* Compra realizada com sucesso;
* Produto sem estoque;
* Produto inexistente;
* Falha no pagamento.

### Testes de Integração

Validação da conexão e operação do banco de dados SQLite utilizando banco temporário para os testes.

### Testes com Mock

Utilização de dublês de teste para simular o Gateway de Pagamento, evitando chamadas externas reais durante a execução dos testes.

### Testes BDD

Implementação de cenários em Gherkin utilizando Pytest-BDD para validar o fluxo de compra com sucesso.

### Testes de Contrato de API

Utilização do Tavern para validar:

* Status HTTP;
* Estrutura do JSON;
* Tipos dos dados retornados pela API.

### Testes End-to-End

Automação do fluxo completo de compra utilizando Selenium WebDriver em modo Headless.

---

## Cobertura de Testes

A suíte de testes foi configurada para exigir cobertura mínima de 90%.

Resultado obtido:

```text
Total Coverage: 98%
```

Execução:

```bash
pytest --cov=. --cov-fail-under=90
```

---

## Executando o Projeto

### Instalação das Dependências

```bash
pip install -r requirements.txt
```

### Executar a Aplicação

```bash
python app.py
```

A aplicação ficará disponível em:

```text
http://localhost:5000
```

---

## Executando os Testes

### Todos os Testes

```bash
pytest --cov=. --cov-fail-under=90
```

### Testes Unitários

```bash
pytest tests/test_unitario.py
```

### Testes de Integração

```bash
pytest tests/test_integracao_db.py
```

### Testes BDD

```bash
pytest tests/steps/
```

### Testes Tavern

```bash
pytest tests/tests.tavern.yaml
```

### Testes End-to-End

```bash
pytest tests/test_e2e.py
```

---

## Integração Contínua

O projeto utiliza GitHub Actions para automatizar:

* Instalação das dependências;
* Inicialização da aplicação;
* Execução da suíte de testes;
* Verificação da cobertura mínima de 90%.

A pipeline é executada automaticamente a cada push realizado no repositório.

---

## Autor

Fernanda Aparecida Figueiredo da Silva

Projeto desenvolvido para a atividade AP2 de Automação de Testes.
