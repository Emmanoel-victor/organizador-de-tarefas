# Gerenciador de tarefas diarias.
# tarefa= nome, descrição, prioridade, categoria e conclusão.

tarefas=[]

# Adicionar tarefas a lista

def adc_tarefa():
    nome= input("Nome da tarefa:   ")
    descricao=input("Descrição:   ")
    print("1-Alta")
    print('2-Média')
    print("3- Baixa")
    prioridade=int(input("Digite o grau de prioridade:  "))
    categoria=input("Categoria:   ")

    tarefa={
        "nome": nome,
        "descricao": descricao,
        "prioridade": prioridade,
        "categoria": categoria,
        "concluida": False
    }
    tarefas.append(tarefa)
    print("Tarefa adicionada com sucesso!")

# listar todas as tarefas

def listar_tarefas():
    if not tarefas:
        print("Nenhuma tarefa cadastrada.\n")
        return
    for i, tarefa in enumerate(tarefas):
        status = "Concluída" if tarefa["concluida"] else "Pendente"
        print(f"{i + 1}. {tarefa['nome']} [{status}]")
        print(f"Descrição: {tarefa['descricao']}")
        print(f"Prioridade:{tarefa['prioridade']}|Categoria: {tarefa['categoria']}\n")

# Marcar como concluida

def concluir_tarefa():
    listar_tarefas()
    try:
        indice=int(input("Digite o número da tarefa a concluir: ")) - 1
        tarefas[indice]["concluida"] = True
        print("Tarefa marcada como concluída!\n")
    except (IndexError, ValueError):
        print("Tarefa inválida.\n")

# Função para exibir tarefas por prioridade
def tarefas_por_prioridade():
    prioridade = input("Filtrar por prioridade (Alta, Média, Baixa): ")
    filtradas = [t for t in tarefas if t["prioridade"].lower() == prioridade.lower()]
    if not filtradas:
        print("Nenhuma tarefa com essa prioridade.\n")
        return
    for t in filtradas:
        print(f"- {t['nome']} ({t['descricao']}) [{t['categoria']}]")

# Função para exibir tarefas por categoria
def tarefas_por_categoria():
    categoria = input("Filtrar por categoria: ")
    filtradas = [t for t in tarefas if t["categoria"].lower() == categoria.lower()]
    if not filtradas:
        print("Nenhuma tarefa nessa categoria.\n")
        return
    for t in filtradas:
        print(f"- {t['nome']} ({t['descricao']}) [{t['prioridade']}]")

# Menu principal
def menu():
    while True:
        print("\nMENU DE TAREFAS")
        print("1. Adicionar tarefa")
        print("2. Listar tarefas")
        print("3. Marcar tarefa como concluída")
        print("4. Exibir tarefas por prioridade")
        print("5. Exibir tarefas por categoria")
        print("6. Sair")

        escolha = input("Escolha uma opção: ")

        if escolha == "1":
            adc_tarefa()
        elif escolha == "2":
            listar_tarefas()
        elif escolha == "3":
            concluir_tarefa()
        elif escolha == "4":
            tarefas_por_prioridade()
        elif escolha == "5":
            tarefas_por_categoria()
        elif escolha == "6":
            print("👋 Saindo do programa. Até mais!")
            break
        else:
            print("Opção inválida. Tente novamente.\n")

# Executa o menu
menu()