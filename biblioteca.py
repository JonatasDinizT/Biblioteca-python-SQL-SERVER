import pyodbc

dados_conexao = (
    "Driver={SQL Server};" 
    "Server=DESKTOP-QA79KDV\\SQLEXPRESS;" 
    "Database=BIBLIOTECA;"
    "Trusted_Connection=yes;"
)

conexao = pyodbc.connect(dados_conexao)
cursor = conexao.cursor()
print("="*30)
acao = 0
while True:
    try:
        acao = int(input("O que você quer fazer?\n"
                        "[ 1 ] Cadastro\n"
                        "[ 2 ] Ver relatórios\n"
                        "[ 3 ] Sair\n"
                        "Digite um dos números: "))
    except  ValueError:
        print("\033[31mERRO. você não digitou um número\033[0m")
    if acao == 1:
        print("="*30)
        opcao = int(input("Qual cadastro quer realizar?\n"
                        "[ 1 ] Cadastrar cliente\n"
                        "[ 2 ] Cadastrar livro\n"
                        "[ 3 ] Cadastrar autor\n"
                        "[ 4 ] Lincar autor e livro\n"
                        "[ 5 ] Realizar um empréstimo\n"
                        "[ 6 ] Fazer uma devolução\n"
                        "Digite um dos números: "))
        while True:
            if opcao == 1:
                print("="*30)
                print("Cadastro de cliente")
                print("="*30)
                NOME = str(input("Digite o nome do cliente:  ")).strip()
                SEXO = str(input("Digite o sexo do cliente [M/F]:  ")).strip()
                EMAIL = str(input("Digite o email do cliente: ")).strip()
                cursor.execute("INSERT INTO CLIENTE (NOME, SEXO, EMAIL) VALUES (?, ?, ?)", (NOME, SEXO, EMAIL))
                cursor.commit()
                print("\033[32mCadastro realizado com sucesso\033[0m")
                break
            elif opcao == 2:
                print("=" * 30)
                print("Cadastro de livro")
                print("=" * 30)
                NOME = str(input("Digite o nome do livro: ")).strip()
                PAGINAS = str(input("Digite a quantidade de páginas deste livro: ")).strip()
                STATUS = str(input("Digite o status do livro: ")).strip()
                cursor.execute("INSERT INTO LIVRO (NOME, PAGINAS, STATUS) VALUES (?, ?, ?)", (NOME, PAGINAS, STATUS))
                cursor.commit()
                print("\033[32mCadastro realizado com sucesso\033[0m")
                break
            elif opcao == 3:
                print("=" * 30)
                print("Cadastro de autor")
                print("=" * 30)
                NOME = str(input("Digite o nome do autor: ")).strip()
                SEXO = str(input("Digite o sexo do autor [M/F]: ")).strip()
                NASC = str(input("Digite a data de nascimento do autor: ")).strip()
                MORTE = str(input("Digite a data da morte do autor: ")).strip()
                if MORTE.strip() == '':
                    MORTE = None
                print("\033[32mCadastro realizado com sucesso\033[0m")
                cursor.execute("INSERT INTO AUTOR (NOME,SEXO,NASC,MORTE) VALUES (?, ?, ?, ?)", (NOME, SEXO, NASC,MORTE,))
                cursor.commit()
                break
            elif opcao == 4:
                print("=" * 30)
                print("Lincando autor e livro")
                print("=" * 30)
                ID_AUTOR = int(input("Digite o ID do autor: ")).strip()
                ID_LIVRO = int(input("Digite o ID do livro: ")).strip()
                cursor.execute("INSERT INTO AUTOR_LIVRO VALUES (?, ?)", (ID_AUTOR, ID_LIVRO))
                cursor.commit()
                print("\033[32mlink realizado com sucesso\033[0m")
                break
            elif opcao == 5:
                print("=" * 30)
                print("Empréstimo")
                print("=" * 30)
                RETIRADA = str(input("Digite a data de retirada do livro: ")).strip()
                DEVOLUCAO = str(input("Digite a data de devolução do livro: ")).strip()
                STATUS = str(input("Digite o status do empréstimo: ")).strip()
                ID_CLIENTE = int(input("Digite o ID do cliente: ")).strip()
                ID_AUTOR_LIVRO = int(input("Digite o ID do autor_livro: ")).strip()
                cursor.execute("INSERT INTO EMPRESTIMO VALUES (?, ?, ?, ?, ?)", (RETIRADA, DEVOLUCAO, STATUS, ID_CLIENTE, ID_AUTOR_LIVRO))
                cursor.commit()
                print("\033[32mEmpréstimo realizado com sucesso\033[0m")
                break
            elif opcao == 6:
                NOME = str(input("Digite o nome que consta no empréstimo: ")).strip()
                ID_EMPRESTIMO = int(input("Digite o ID do empréstimo: ")).strip()
                cursor.execute("EXEC DEVOLUCAO ?, ?", (NOME, ID_EMPRESTIMO))
                cursor.commit()
                print("Devolução realizada com sucesso")
                break
            else:
                print("\033[31mERRO.Digite um número válido\033[0m")
                opcao = int(input("Digite novamente: "))
            

    elif acao == 2:
        print("="*31)
        opcao = int(input("Qual relatório você deseja ver?\n"
                        "===============================\n"
                        "[ 1 ] Relatório dos livros\n"
                        "[ 2 ] Relatório dos empréstimos\n"
                        "[ 3 ] Relatório dos clientes\n"
                        "Digite um dos números: "))
        while True:
            if opcao == 1:
                cursor.execute("SELECT * FROM V_LIVROS")
                dados = cursor.fetchall()
                print('='*80)
                for linha in dados:
                    print(f"Nome: {linha[0]}, Autor: {linha[1]}, Status: {linha[2]}")
                    print('='*80)
                break

            elif opcao == 2:
                cursor.execute("SELECT * FROM EMPRESTIMO")
                print("="*120)
                dados = cursor.fetchall()
                for linha in dados:
                    print(f"ID emprésrimo: {linha[0]}, Retirada: {linha[1]}, Devolução: {linha[2]}, Status: {linha[3]}, ID cliente: {linha[4]}, ID autor-livro: {linha[5]}")
                    print("="*120)
                break
            
            elif opcao == 3:
                cursor.execute("SELECT * FROM V_RELATORIO")
                dados = cursor.fetchall()
                print("="*80)
                for linha in dados:
                    print(f"Cliente: {linha[0]}, Livro: {linha[1]}, Autor: {linha[2]}, Status: {linha[3]}, Retirada: {linha[4]}, Devolução: {linha[5]}")
                    print("="*120)
                break
            else:
                print("\033[31mERRO.Digite um número válido\033[0m")
                opcao = int(input("Digite novamente: "))
    elif acao == 3:
        break
    else:
        print("\033[31mERRO.Digite um número válido\033[0m")

cursor.close()
conexao.close()


