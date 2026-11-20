from conexao import conectar
from funcoes import *

opcao = 1
conexao = conectar()

if conexao is not None:
    try:
        while opcao != 7:
            print("""
            1) Listar reclamações
            2) Adicionar reclamação
            3) Pesquisar reclamação
            4) Atualizar reclamação
            5) Remover reclamação
            6) Quantidade de reclamações
            7) Sair
            """)

            try:
                opcao = int(input("Digite sua opção: "))
            except ValueError:
                print("Digite apenas números.")
                continue

            if opcao == 1:
                listar_reclamacoes(conexao)
            elif opcao == 2:
                adicionar_reclamacao(conexao)
            elif opcao == 3:
                pesquisar_reclamacao(conexao)
            elif opcao == 4:
                atualizar_reclamacao(conexao)
            elif opcao == 5:
                remover_reclamacao(conexao)
            elif opcao == 6:
                quantidade_reclamacoes(conexao)
            elif opcao == 7:
                print("Saindo...")
            else:
                print("Opção inválida.")

    finally:
        conexao.close()
        print("Programa finalizado! Obrigado por usar.")