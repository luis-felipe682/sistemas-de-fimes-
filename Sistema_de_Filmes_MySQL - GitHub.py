# PRÁTICA: Sistema de Lista de Filmes/Séries integrado ao MySQL

from operacoesbd import criarConexao, encerrarConexao, insertNoBancoDados, listarBancoDados, atualizarBancoDados, excluirBancoDados

# Abre a conexão com o banco (ajuste a senha conforme o seu MySQL)
conexao = criarConexao("localhost", "root", "SUA_SENHA_AQUI", "filmes_db")

while True:
    print("\n1) Listar \n2) Registrar \n3) Quantidade \n4) Pesquisar \n5) Remover \n6) Atualizar \n7) Marcar como assistido \n8) Sair")
    opcao = int(input("Digite a sua opção: "))

    if opcao == 1:
        sql = "SELECT id, titulo, genero, ano, assistido FROM filmes"
        resultados = listarBancoDados(conexao, sql)
        if len(resultados) > 0:
            print("Lista de Filmes/Séries")
            for item in resultados:
                status = "Visto" if item[4] else "Não visto"
                print(f"- [{item[0]}] {item[1]} ({item[3]}) - {item[2]} - {status}")
        else:
            print("Não temos filmes cadastrados.")

    elif opcao == 2:
        titulo = input("Digite o título: ")
        genero = input("Digite o gênero: ")
        ano = int(input("Digite o ano: "))
        sql = "INSERT INTO filmes (titulo, genero, ano) VALUES (%s, %s, %s)"
        insertNoBancoDados(conexao, sql, (titulo, genero, ano))
        print("Filme registrado com sucesso!")

    elif opcao == 3:
        sql = "SELECT COUNT(*) FROM filmes"
        resultado = listarBancoDados(conexao, sql)
        print("Atualmente tem(os)", resultado[0][0], "filme(s)/série(s)")

    elif opcao == 4:
        posicao = int(input("Digite o ID do filme: "))
        sql = "SELECT titulo, genero, ano, assistido FROM filmes WHERE id = %s"
        resultado = listarBancoDados(conexao, sql, (posicao,))
        if resultado:
            titulo, genero, ano, assistido = resultado[0]
            status = "Visto" if assistido else "Não visto"
            print(f"Encontrado: {titulo} ({ano}) - {genero} - {status}")
        else:
            print("ID informado é inválido!")

    elif opcao == 5:
        posicao = int(input("Digite o ID do filme a ser removido: "))
        sql = "DELETE FROM filmes WHERE id = %s"
        linhas = excluirBancoDados(conexao, sql, (posicao,))
        if linhas > 0:
            print("Filme removido com sucesso!")
        else:
            print("ID informado é inválido!")

    elif opcao == 6:
        posicao = int(input("Digite o ID do filme a ser atualizado: "))
        novo_titulo = input("Digite o novo título: ")
        novo_genero = input("Digite o novo gênero: ")
        novo_ano = int(input("Digite o novo ano: "))
        sql = "UPDATE filmes SET titulo = %s, genero = %s, ano = %s WHERE id = %s"
        linhas = atualizarBancoDados(conexao, sql, (novo_titulo, novo_genero, novo_ano, posicao))
        if linhas > 0:
            print("Filme atualizado com sucesso!")
        else:
            print("ID informado é inválido!")

    elif opcao == 7:
        posicao = int(input("Digite o ID do filme assistido: "))
        sql = "UPDATE filmes SET assistido = TRUE WHERE id = %s"
        linhas = atualizarBancoDados(conexao, sql, (posicao,))
        if linhas > 0:
            print("Filme marcado como assistido!")
        else:
            print("ID informado é inválido!")

    elif opcao == 8:
        encerrarConexao(conexao)
        break

    else:
        print("Opção Inválida")

print("Até a próxima sessão de cinema!")
