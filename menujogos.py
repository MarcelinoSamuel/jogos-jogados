# meu gerenciador de jogos
import sqlite3
from pathlib import Path

# o banco fica na mesma pasta deste arquivo
pasta = Path(__file__).parent
conexao = sqlite3.connect(pasta / "jogos_jogados.db")

# cria a tabela se ainda não existir
conexao.execute("""
    CREATE TABLE IF NOT EXISTS jogos_jogados (
        id INTEGER PRIMARY KEY,
        nome TEXT NOT NULL,
        genero TEXT
    )
""")

# cria a coluna horas se ainda não tiver
colunas = [c[1] for c in conexao.execute("PRAGMA table_info(jogos_jogados)")]
if "horas" not in colunas:
    conexao.execute("ALTER TABLE jogos_jogados ADD COLUMN horas INTEGER")

# mostra os jogos
def listar():
    for id, nome, genero, horas in conexao.execute("SELECT id, nome, genero, COALESCE(horas, 0) FROM jogos_jogados"):
        print(f"{id} - {nome} ({genero}): {horas}h")

# o menu
while True:
    print("\n1 - Listar jogos")
    print("2 - Adicionar jogo")
    print("3 - Registrar horas jogadas")
    print("4 - Sair")
    print("5 - Apagar jogo")
    print("6 - Remover horas")
    opcao = input("Escolha: ")

    if opcao == "1":
        listar()

    elif opcao == "2":
        nome = input("Nome: ")
        genero = input("Gênero: ")
        conexao.execute("INSERT INTO jogos_jogados (nome, genero) VALUES (?, ?)", (nome, genero))
        conexao.commit()
        print("Jogo salvo!")

    elif opcao == "3":
        listar()
        numero = input("Número do jogo: ")
        horas = input("Horas que jogou agora: ")
        if numero.isdecimal() and horas.isdecimal():
            resultado = conexao.execute("UPDATE jogos_jogados SET horas = COALESCE(horas, 0) + ? WHERE id = ?", (int(horas), int(numero)))
            conexao.commit()
            # vê se achou o jogo
            if resultado.rowcount:
                print("Horas salvas!")
            else:
                print("Jogo não encontrado")
        else:
            print("Digite só números inteiros")

    elif opcao == "4":
        break

    elif opcao == "5":
        listar()
        numero = input("Número do jogo para apagar: ")
        conexao.execute("DELETE FROM jogos_jogados WHERE id = ?", (numero,))
        conexao.commit()
        listar()

    elif opcao == "6":
        listar()
        numero = input("Número do jogo: ")
        horas = input("Horas para remover: ")
        if numero.isdecimal() and horas.isdecimal():
            # MAX não deixa ficar negativo
            resultado = conexao.execute("UPDATE jogos_jogados SET horas = MAX(0, COALESCE(horas, 0) - ?) WHERE id = ?", (int(horas), int(numero)))
            conexao.commit()
            if resultado.rowcount:
                print("Horas removidas!")
            else:
                print("Jogo não encontrado")
        else:
            print("Digite só números inteiros")

    else:
        print("Opção inválida")

conexao.close()
