# Sistema Bancário Simples em Python

Este é um projeto de um sistema bancário interativo rodando diretamente no terminal (linha de comando). O objetivo principal é demonstrar a aplicação de conceitos fundamentais da programação e da linguagem Python de forma prática e organizada.

O projeto foi estruturado com foco em boas práticas, código limpo, tratamento de exceções básicas e modularização por meio de funções.

## Funcionalidades

1. **Criar Conta:** Cadastra um novo cliente solicitando Nome, CPF e um saldo inicial. O sistema valida automaticamente se o CPF já existe ou se o saldo inicial inserido é negativo.
2. **Depositar:** Permite adicionar fundos a uma conta existente após a validação do CPF. Não são aceitos valores negativos ou nulos.
3. **Sacar:** Permite a retirada de dinheiro da conta cadastrada, garantindo que o usuário tenha saldo suficiente em conta e que o valor do saque seja válido.
4. **Exibir Extrato:** Imprime na tela os dados do titular e uma lista numerada contendo todo o histórico de movimentações daquela conta, além do saldo atualizado.

## Modelagem dos Dados

Para armazenar as informações temporariamente durante a execução, o sistema utiliza o CPF como chave única de busca, mapeando para um dicionário com os detalhes da conta:

```python
contas = {
    "12345678900": {
        "nome": "Maria Silva",
        "cpf": "12345678900",
        "saldo": 150.00,
        "extrato": [
            "Depósito inicial: R$ 100.00",
            "Depósito: R$ 50.00"
        ]
    }
}
