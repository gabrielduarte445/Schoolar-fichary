import aluno 

t=[]
while True:
    aluno.escreva("Menu do sistema")
    print("Escolha uma das opções abaixo:",
	    "\n 1-Cadastrar aluno. \n 2-Listar alunos.",
	    "\n 3-Relatório da turma.\n 4-Buscar aluno",
	    "\n 5-Editar aluno \n 6-Excluir aluno \n 7- Sair")
    opc=int(input("Opção a escolher: ")) 
    if opc==1:
        aluno.inserir(t)
    elif opc==2:
        aluno.exibiralunos(t)
    elif opc==3:
        aluno.exibirrelatorio(t) 
    elif opc==4:
        aluno.buscar(t)
    elif opc==5:
        aluno.editaraluno(t)
    elif opc==6:
        aluno.excluir(t)
    elif opc==7:
        break
    else:
        print("\033[31mErro! Escolha uma opção válida.\033[m")

print("\n\033[35m<VOLTE SEMPRE>\033[m")import aluno 
