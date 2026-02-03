def linha(tam):
    print('-'*tam)


def escreva(msg):
    tam=len(msg)+16
    print("~"*tam)
    print(f"{msg:^{tam}}") 
    print("~"*tam)
    
    
def cadastro():
    aluno=dict()
    notas=list()
    while True:
        aluno['Nome']=str(input('Nome do aluno: '))
        if aluno['Nome'].strip()!='':
            break
        print("\033[31mErro!Escreva um nome válido.\033[m") 
            
    numnotas=int(input(f"Quantas unidades {aluno['Nome']} vai ter em seu registro? "))
    for i in range(0,numnotas):
       while True:
           nota=float(input(f"Nota da {i+1}° unidade: "))
           if 0<=nota<=10:
               break
           print("\033[31mErro! Insira uma nota de 0 a 10.\033[m")
           
       notas.append(nota)
    aluno['Notas']=notas   
    return aluno

def media(lst):
    media= sum(lst)/len(lst)
    return media


def sit(med):
    return 'Aprovado' if med>=7 else 'Recuperação' if med>=5 else 'Reprovado'        

def resumoaluno(aluno):
    m=media(aluno['Notas'])
    aluno['Média']=m
    aluno['Situação']=sit(m)
    return aluno 

def inserir(tur):   
    linha(30) 
    aluno=cadastro()
    aluno=resumoaluno(aluno)
    tur.append(aluno)
    linha(30)
    print("\033[32mAluno cadastrado com sucesso!\033[m") 
    linha(30)
    return tur
    
    
def exibiralunos(turma):
     if turma: 
        linha(30)
        print("Alunos da turma".center(30))        
        linha(30)        
        print(f'{"ind":<3}{"Nome":^10}{"Média":^5}{"Situação":>10}')
        linha(30)    
        for i,aluno in enumerate(turma):
            print(f'{i:^3}{aluno["Nome"]:^10}{aluno["Média"]:^5.2f}{aluno["Situação"]:>10}')
     else:
         print("Nenhum aluno foi cadastrado!")   
         

def contador(turma):   
    contapr=contrec=contrep=somamed=0
    for aluno in turma:    
        somamed+=aluno['Média'] 
        if aluno['Situação']=="Aprovado":
            contapr+=1
        elif aluno['Situação']=="Recuperação":
            contrec+=1
        else:
            contrep+=1 
    return somamed,contapr,contrec,contrep
    
              
def exibirrelatorio(turma):
    if turma:
        soma,apr,rec,rep=contador(turma)
        linha(30)               
        print("Relatório geral da turma".center(30))
        linha(30)
        print(f'{"Média geral da turma:":<25}{soma/len(turma):3.2f}')
        print(f'{"qtd de alunos reprovados:":<25}{rep:>3}')
        print(f'{"qtd de alunos em recup:":<25}{rec:>3}')
        print(f'{"qtd de alunos Aprovados:":<25}{apr:>3}')
    else:
        print("Erro! Não foi possível exibir relatório, nenhum aluno foi cadastrado.")

def buscar(msg,turma):
    if turma:
        nome=input(msg).upper()
        enc=False 
        for aluno in turma:
            if aluno["Nome"].upper()==nome:
                linha(30)
                print("Aluno encontrado".center(30))
                linha(30)
                print(f'{"Nome"} = {aluno ["Nome"]}')
                for i,nota in enumerate(aluno['Notas']):
                    print(f'Nota da {i+1}° unidade: {nota}')
                print(f'{"Média"} = {aluno ["Média"]} ;')
                print(f'{"Situação"} = {aluno["Situação"]} ;')
                linha(30) 
                enc=True
                break
        if enc==False:
            print("Aluno não encontrado")
            
    else:
        print("Nenhum aluno cadastrado!")

def editaraluno(turma):
    if turma:
        nome=input("Nome para edição: ").upper()
        enc=False 
        for aluno in turma:
            if aluno["Nome"].upper()==nome:
                linha(30)  
                print(f'{"Nome"} = {aluno ["Nome"]}')
                print(f'{"Média"} = {aluno ["Média"]} ;')
                print(f'{"Situação"} = {aluno["Situação"]} ;')
                linha(30) 
                enc=True
                escreva("Menu de edição")
                print("1-Alterar Nome \n 2-Alterar Notas \n 3-Cancelar")
                italt=int(input("Digite a opção para alterar:"))
                if italt==1:
                     while True:
                            aluno['Nome']=str(input('Novo nome do aluno: '))
                            if aluno['Nome'].strip()!='':
                                  break
                            print("\033[31mErro!Escreva um nome válido.\033[m") 
                     print(f'\033[32mNome modificado com sucesso\033[m')
                elif italt==2:
                    notas=[]
                    for i,nota in enumerate(aluno["Notas"]):
                        while True:
                           notas.append(float(input(f"Nova nota da {i+1}° unidade.")))
                           if 0<=nota<=10:
                               break
                           print("\033[31mErro! Insira uma nota de 0 a 10.\033[m")
                    print("\033[32mNotas modificadas com sucesso\033[m")
                    aluno['Notas']=notas
                    aluno['Média']=media(aluno['Notas'])
                    aluno['Situação']=sit(aluno['Média'])
                elif italt==3:
                    print("\033[mServiço Cancelado\033[m") 
        if enc==False:
            print("Aluno não encontrado")
       
    else:
        print("Nenhum aluno cadastrado!")
    
def excluir(turma):
    if turma:
        linha(30)
        nome=input("Nome para excluir: ").upper()        
        enc=None
        for aluno in turma:
            if aluno["Nome"].upper()==nome:
                linha(30)
                print(f'{"Nome"} = {aluno ["Nome"]}')
                print(f'{"Média"} = {aluno ["Média"]} ;')
                print(f'{"Situação"} = {aluno["Situação"]} ;')
                linha(30) 
                enc=aluno
                break
        if enc:   
            while True:
                opc=input("Você tem certeza que quer excluir aluno[S/N]? ").upper()
                if opc in ("S","N"):
                      break                                
                print('Erro! Digite apenas S ou N pra opção.') 
            if opc=='S':
                 turma.remove(enc) 
                 print('Aluno removido com sucesso!')
            else:
                 print('Operação cancelada!')                      
        if enc is None:
            print("Aluno não encontrado")
    else: 
        print("Nenhum aluno cadastrado!")
