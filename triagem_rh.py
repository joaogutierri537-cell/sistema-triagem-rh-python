candidatos = []

def cadastrar_candidato():
    usuario = input("Escreva seu nome: ")
    data = int(input("Digite sua idade: "))
    ti = input("Escreva em qual linguagem/tecnlogia é formado: ")
    ti = ti.strip().lower()

    data = str(data)
    dicionario = {
        "nome": usuario,
        "idade": data,
        "tecnologia": ti 
    }
    candidatos.append(dicionario)


while True:
    opcao = input("1-Escrever \n2-Verificação de qualificação \n3-Verificar planilha \n4-Exporta para excel somente os qualificados \n5-Exportar todos para excel \n6-Parar \nAo escolha uma dessas opção, escreva seu numero:" + " ")
    if opcao == "1":
        cadastrar_candidato()
    elif opcao == "2":

        print("-" * 42)
        print(f"{'NOME':<15} | {'IDADE':<8} | {'TECNOLOGIA':<15}")
        print("-" * 42)
        
        for verificacao in candidatos:
            
            if "python" in verificacao["tecnologia"]:
                nome = verificacao["nome"]
                idade = verificacao["idade"]
                tec = verificacao["tecnologia"]
                print(f"{nome:<15} | {idade:<8} | {tec:<15}")
        print("-" * 42)

    elif opcao == "3":
        print("-" * 42)
        print(f"{'NOME':<15} | {'IDADE':<8} | {'TECNOLOGIA':<15}")
        print("-" * 42)

        for verificacao in candidatos:
                nome = verificacao["nome"]
                idade = verificacao["idade"]
                tec = verificacao["tecnologia"]
                print(f"{nome:<15} | {idade:<8} | {tec:<15}")
        print("-" * 42)

    elif opcao == "4":
        with open("aprovados.csv", "w", encoding="utf-8") as arquivo:
            arquivo.write("NOME;IDADE;TECNOLOGIA\n")
            
            for verificacao in candidatos:
                if "python" in verificacao["tecnologia"]:
                    nome = verificacao["nome"]
                    idade = verificacao["idade"]
                    arquivo.write(f"{nome};{idade};python\n")
                    
        print("Planilha 'aprovados.csv' exportada com sucesso!")

    elif opcao == "5":
        with open("todos_candidatos.csv", "w", encoding="utf-8") as arquivo:
            arquivo.write("NOME;IDADE;TECNOLOGIA\n")

            print("-" * 42)
            print(f"{'NOME':<15} | {'IDADE':<8} | {'TECNOLOGIA':<15}")
            print("-" * 42)

            for verificacao in candidatos:
                nome = verificacao["nome"]
                idade = verificacao["idade"]
                tec = verificacao["tecnologia"]
                print(f"{nome:<15} | {idade:<8} | {tec:<15}")
                arquivo.write(f"{nome};{idade};{tec}\n")
    
    elif opcao == "6":
        print("Finalizando")
        break