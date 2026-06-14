from banco import *

#criando o bando de dados
criar_tabela()

#opcoes
while True:
    print("\n=== TO-DO LIST ===")
    print("1 - Adicionar tarefa")
    print("2 - Listar tarefas")
    print("3 - Concluir tarefa")
    print("4 - Deletar tarefa")
    print("0 - Sair")

    #input de escolha
    opcao = input("Escolha: ")

    #acoes p/ cada opcao
    if opcao == "1":
        nome = input("Digite a tarefa: ")
        adicionar_tarefa(nome)
        print("Tarefa adicionada.")
    elif opcao == "2":
        tarefas = listar_tarefas()
        print("\n=== TAREFAS ===")
        for tarefa in tarefas:
            status = "✅" if tarefa[2] == 1 else "❌"
            print(
                f"{tarefa[0]} - "
                f"{status} "
                f"{tarefa[1]}"
            )
    elif opcao == "3":
        id_tarefa = int(input("ID da tarefa: "))
        concluir_tarefa(id_tarefa)
        print("Tarefa concluída.")
    elif opcao == "4":
        id_tarefa = int(input("ID da tarefa: "))
        deletar_tarefa(id_tarefa)
        print("Tarefa deletada.")
    elif opcao == "0":
        print("Saindo...")
        break
    else:
        print("Opção inválida.")