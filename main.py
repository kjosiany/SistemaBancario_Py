"""
Sistema Bancário Simples - Terminal
------------------------------------
Este script simula um sistema bancário básico rodando em linha de comando.
Ideal para quem está aprendendo Python, pois usa conceitos como:
- Dicionários e listas
- Funções
- Loops (while)
- Estruturas condicionais (if/elif/else)
- Validação de entradas do usuário
"""



contas = {}


def criar_conta():
    """Solicita os dados do titular e cria uma nova conta bancária."""
    print("\n--- Criar Nova Conta ---")
    nome = input("Digite o nome do titular: ").strip()
    cpf = input("Digite o CPF (somente números): ").strip()

    if cpf in contas:
        print("Erro: já existe uma conta cadastrada com esse CPF.")
        return

    if not nome or not cpf:
        print("Erro: nome e CPF são obrigatórios.")
        return

    try:
        saldo_inicial = float(input("Digite o saldo inicial: R$ "))
    except ValueError:
        print("Erro: valor inválido. Use apenas números (ex: 100.50).")
        return

    if saldo_inicial < 0:
        print("Erro: o saldo inicial não pode ser negativo.")
        return

    contas[cpf] = {
        "nome": nome,
        "cpf": cpf,
        "saldo": saldo_inicial,
        "extrato": []  
    }

    if saldo_inicial > 0:
        contas[cpf]["extrato"].append(f"Depósito inicial: R$ {saldo_inicial:.2f}")

    print(f"Conta criada com sucesso para {nome}!")



def buscar_conta():
    """Pede o CPF e retorna a conta correspondente, se existir."""
    cpf = input("Digite o CPF da conta: ").strip()

    if cpf not in contas:
        print("Erro: conta não encontrada.")
        return None

    return contas[cpf]


def depositar():
    """Deposita um valor na conta informada, validando o valor."""
    print("\n--- Depositar ---")
    conta = buscar_conta()

    if conta is None:
        return 

    try:
        valor = float(input("Digite o valor do depósito: R$ "))
    except ValueError:
        print("Erro: valor inválido. Use apenas números (ex: 50.00).")
        return

    if valor <= 0:
        print("Erro: o valor do depósito deve ser maior que zero.")
        return

    conta["saldo"] += valor
    conta["extrato"].append(f"Depósito: R$ {valor:.2f}")

    print(f"Depósito realizado com sucesso! Novo saldo: R$ {conta['saldo']:.2f}")


def sacar():
    """Saca um valor da conta informada, verificando saldo disponível."""
    print("\n--- Sacar ---")
    conta = buscar_conta()

    if conta is None:
        return

    try:
        valor = float(input("Digite o valor do saque: R$ "))
    except ValueError:
        print("Erro: valor inválido. Use apenas números (ex: 50.00).")
        return

    if valor <= 0:
        print("Erro: o valor do saque deve ser maior que zero.")
        return

    if valor > conta["saldo"]:
        print("Erro: saldo insuficiente para realizar o saque.")
        return

    conta["saldo"] -= valor
    conta["extrato"].append(f"Saque: R$ {valor:.2f}")

    print(f"Saque realizado com sucesso! Novo saldo: R$ {conta['saldo']:.2f}")



def exibir_extrato():
    """Mostra o histórico de operações e o saldo atual da conta."""
    print("\n--- Extrato ---")
    conta = buscar_conta()

    if conta is None:
        return

    print(f"\nTitular: {conta['nome']}")
    print(f"CPF: {conta['cpf']}")
    print("-" * 30)

    if not conta["extrato"]:
        print("Nenhuma movimentação registrada.")
    else:
        for i, operacao in enumerate(conta["extrato"], start=1):
            print(f"{i}. {operacao}")

    print("-" * 30)
    print(f"Saldo atual: R$ {conta['saldo']:.2f}")



def exibir_menu():
    """Mostra as opções disponíveis para o usuário."""
    print("\n===== SISTEMA BANCÁRIO =====")
    print("1. Criar conta")
    print("2. Depositar")
    print("3. Sacar")
    print("4. Exibir extrato")
    print("5. Sair")
    print("=============================")


def main():
    """Função principal que controla o loop do menu interativo."""
    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            criar_conta()
        elif opcao == "2":
            depositar()
        elif opcao == "3":
            sacar()
        elif opcao == "4":
            exibir_extrato()
        elif opcao == "5":
            print("Obrigado por usar o sistema bancário. Até logo!")
            break 
        else:
            print("Opção inválida. Por favor, escolha um número de 1 a 5.")


if __name__ == "__main__":
    main()
