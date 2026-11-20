def listar_reclamacoes(conexao):
    cursor = conexao.cursor()
    cursor.execute("SELECT * FROM Reclamacoes")
    #Retorna todos os registros da consulta
    reclamacoes = cursor.fetchall()
    cursor.close()

    if reclamacoes:
        print(">>> Lista de Reclamações <<<")
        for i in reclamacoes:
            #i[0] = codigo / i[1] = nome / i[2] = reclamacao
            print(f"{i[0]} - {i[1]} reclamou sobre: {i[2]}")
    else:
        print("Nenhuma reclamação foi encontrada.")


def adicionar_reclamacao(conexao):
    nome = input("Digite seu nome (ou ENTER para Anônimo): ").strip() or "Anônimo"
    reclamacao = input("Digite a reclamação: ").strip()

    if not reclamacao:
        print("A reclamação não pode ser vazia.")
        return

    cursor = conexao.cursor()
    cursor.execute("INSERT INTO Reclamacoes (nome, reclamacao) VALUES (%s, %s)",
                   (nome, reclamacao))
    #Confirma a gravacao dos dados no banco
    conexao.commit()

    print(f"Reclamação adicionada com sucesso! Código: {cursor.lastrowid}")
    cursor.close()


def pesquisar_reclamacao(conexao):
    try:
        codigo = int(input("Digite o código da reclamação: "))
    except ValueError:
        print("Digite apenas números.")
        return

    cursor = conexao.cursor()
    cursor.execute("SELECT * FROM reclamacoes WHERE codigo = %s",
                   (codigo,))
    #Retorna apenas um registro ou None
    reclamacao = cursor.fetchone()
    cursor.close()

    if reclamacao:
        print(f"""
        Código: {reclamacao[0]}
        Responsável: {reclamacao[1]}
        Reclamação: {reclamacao[2]}
        """)
    else:
        print("Nenhuma reclamação foi encontrada para o código informado.")


def atualizar_reclamacao(conexao):
    try:
        codigo = int(input("Digite o código da reclamação: "))
    except ValueError:
        print("Digite apenas números.")
        return

    cursor = conexao.cursor()
    cursor.execute("SELECT * FROM Reclamacoes WHERE codigo = %s",
                   (codigo,))
    reclamacao = cursor.fetchone()

    if not reclamacao:
        print("Não existe reclamação para o código informado.")
        cursor.close()
        return

    nome = input("Digite seu nome (ou ENTER para Anônimo): ").strip() or "Anônimo"
    reclamacao = input("Digite a reclamação atualizada: ").strip()

    if not reclamacao:
        print("A reclamação não pode ser vazia.")
        cursor.close()
        return

    cursor.execute("UPDATE Reclamacoes SET nome = %s, reclamacao = %s WHERE codigo = %s",
                   (nome, reclamacao, codigo))
    conexao.commit()
    cursor.close()

    print("Reclamação atualizada com sucesso!")


def remover_reclamacao(conexao):
    try:
        codigo = int(input("Digite o código da reclamação: "))
    except ValueError:
        print("Digite apenas números.")
        return

    cursor = conexao.cursor()
    cursor.execute("DELETE FROM Reclamacoes WHERE codigo = %s",
                   (codigo,))
    conexao.commit()
    #Verifica quantas linhas foram afetadas pela exclusao
    removidas = cursor.rowcount
    cursor.close()

    if removidas:
        print("Reclamação removida com sucesso!")
    else:
        print("Não existe reclamação para o código informado.")


def quantidade_reclamacoes(conexao):
     cursor = conexao.cursor()
     cursor.execute("SELECT COUNT(*) FROM Reclamacoes")
     #[0] extrai apenas o número da tupla retornada
     quantidade = cursor.fetchone()[0]
     cursor.close()

     print(f"Atualmente temos {quantidade} reclamações.")