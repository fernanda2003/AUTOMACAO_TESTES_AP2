from unittest.mock import patch
from app import app


def test_index_retorna_html():
    cliente = app.test_client()

    resposta = cliente.get("/")

    assert resposta.status_code == 200
    assert b"GeekStore" in resposta.data


def test_listar_produtos_retorna_json(db_connection):
    cliente = app.test_client()

    resposta = cliente.get("/produtos")
    dados = resposta.get_json()

    assert resposta.status_code == 200
    assert "produtos" in dados
    assert len(dados["produtos"]) == 2
    assert dados["produtos"][0]["nome"] == "Mouse"


@patch("app.GatewayPagamento")
def test_comprar_com_sucesso(mock_gateway, db_connection):
    mock_gateway.return_value.processar_pagamento.return_value = True

    cliente = app.test_client()

    resposta = cliente.post("/comprar", json={
        "produto_id": 1
    })

    dados = resposta.get_json()

    assert resposta.status_code == 200
    assert dados["mensagem"] == "Compra realizada com sucesso"


@patch("app.GatewayPagamento")
def test_comprar_produto_sem_estoque(mock_gateway, db_connection):
    mock_gateway.return_value.processar_pagamento.return_value = True

    cliente = app.test_client()

    resposta = cliente.post("/comprar", json={
        "produto_id": 2
    })

    dados = resposta.get_json()

    assert resposta.status_code == 400
    assert dados["erro"] == "Produto sem estoque"


@patch("app.GatewayPagamento")
def test_comprar_produto_inexistente(mock_gateway, db_connection):
    mock_gateway.return_value.processar_pagamento.return_value = True

    cliente = app.test_client()

    resposta = cliente.post("/comprar", json={
        "produto_id": 999
    })

    dados = resposta.get_json()

    assert resposta.status_code == 400
    assert dados["erro"] == "Produto não encontrado"