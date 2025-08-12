'''4 - Faça um programa em Python que simula as operações de um banco. O programa deve apresentar um
menu com as seguintes opções:
1. Depositar (O programa deve pedir o valor a ser depositado e somá-lo ao saldo)
2. Sacar (O programa deve pedir o valor a ser sacado e subtrair do saldo, desde que o valor seja menor ou
igual ao saldo disponível)
3. Consultar Saldo (O programa deve exibir o saldo atual)
4. Sair (O programa termina)
O programa deve manter um saldo inicial de R$ 200.00 e permitir ao usuário realizar operações até que ele
escolha a opção "Sair". Usar funções.

'''

'''Função que exibe o menu principal do sistema bancário'''
def menu():
    print("{:*^40}".format('BEM-VINDO(A) AO SISTEMA DE BANCO'))
    print("1. Depositar\n2. Sacar\n3. Consultar Saldo\n4. Sair")

''' Função que realiza depósito'''
def depositar(saldo):
    print("{:*^40}".format("DEPÓSITO"))
    valor = float(input("Digite o valor a ser depositado: R$ "))
    saldo += valor  #Adiciona o valor ao saldo
    print(f"Depósito realizado com sucesso!\nSaldo atual: R$ {saldo:.2f}")
    return saldo  #Retorna o novo saldo

'''Função que realiza saque'''
def sacar(saldo):
    print("{:*^40}".format("SAQUE"))
    valor = float(input("Digite o valor a ser sacado: R$ "))
    
    '''Verifica se há saldo suficiente para o saque'''
    if valor > saldo:
        print("Saldo insuficiente! O valor a ser sacado é maior que o saldo disponível.")
    else:
        saldo -= valor #Subtrai o valor do saldo
        print(f"Saque realizado com sucesso!\nSaldo atual: R$ {saldo:.2f}")
    
    return saldo #Retorna o novo saldo

'''Função que exibe o saldo atual'''

def consultar_saldo(saldo):
    print(f"Saldo atual: R$ {saldo:.2f}")

'''Função principal que controla o fluxo do programa'''
def main():
    saldo = 200.0  #Saldo inicial
    while True:
        menu()  #Exibe o menu
        opcao = input("Escolha uma opção: ")

        '''Verifica a opção escolhida e chama a função correspondente'''
        if opcao == '1':
            saldo = depositar(saldo)
        elif opcao == '2':
            saldo = sacar(saldo)
        elif opcao == '3':
            consultar_saldo(saldo)
        elif opcao == '4':
            print("Saindo do sistema. Obrigado!")
            break  #Encerra o programa
        else:
            print("Opção inválida. Tente novamente.")

'''Início da execução do programa'''
if __name__ == "__main__":
    main()
